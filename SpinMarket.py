"""

SPINMARKET

GENERAL METHODS


BY:
ATALAY EGE

"""

import numpy as np
import numpy.random as rnd
import networkx as nx
import MarketIndicators as MI
import MIDecisions as MD



def get_R_disto(N):
    """
    Get Gaussian distribution for the wealth of population

    Parameters
    ----------
    N : Size of network

    Returns
    -------
    R1 : Size of sigma1 interval population
    R2 : Size of sigma2 interval population
    R3 : Size of sigma3 interval population

    """
    x1 = rnd.normal(size=N)
    
    x2 = x1[x1<1]
    x2 = x2[x2>-1]
    
    R1 = len(x2)
    
    x3 = x1[x1<2]
    x3 = x3[x3>-2]
    
    R2 = len(x3)-len(x2)
    
    x4 = x1[x1<3]
    x4 = x4[x4>-3]
    
    R3 = len(x4)-R2-R1
    
    R4 = N-R1-R2-R3
    
    return R1,R2,R3,R4



def gen_graph(N,k,Phisto):
    """
    Generate a random initial graph for the whole network

    Parameters
    ----------
    N : Size of the network
    k : Connectivity array of R1,R2,R3, and R4 networks
    Phisto : Price history used to initialise momentum node buy prices

    Returns
    -------
    G : Full graph a networkx object

    """
    
    R1,R2,R3,R4 = get_R_disto(N)
    
    G1 = nx.erdos_renyi_graph(R1, k[0])
    
    G2 = nx.erdos_renyi_graph(R2, k[1])
    
    G3 = nx.erdos_renyi_graph(R3, k[2])
    
    G4 = nx.erdos_renyi_graph(R4, k[3])
    

    
    for i in range(R1):
        
        mode = str(rnd.choice(["mom","mom","mom","mom","mom","voter","voter",
                               "voter","voter","random"]))
        G1.nodes[i]['mode'] = mode
        G1.nodes[i]['imp'] = 1
        
        if mode=="mom":
            
            G1.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            if G1.nodes[i]['pos']==1:
                
                G1.nodes[i]['buy'] = \
                float(rnd.choice(Phisto))
            else:
                G1.nodes[i]['buy'] = 0
            
        elif mode=="random":
            
            G1.nodes[i]['pos'] = int(rnd.choice([1,-1]))
        elif mode=="voter":
            
            G1.nodes[i]['pos'] = int(rnd.choice([1,-1]))
    
    for i in range(R2):
        
        mode = str(rnd.choice(["mom","mom","mom","mom","mom","voter","voter",
                               "voter","voter","random"]))
        G2.nodes[i]['mode'] = mode
        G2.nodes[i]['imp'] = 10
        
        if mode=="mom":
            
            G2.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            if G2.nodes[i]['pos']==1:
                
                G2.nodes[i]['buy'] = \
                float(rnd.choice(Phisto))
            else:
                G2.nodes[i]['buy'] = 0
            
        elif mode=="random":
            
            G2.nodes[i]['pos'] = int(rnd.choice([1,-1]))
        elif mode=="voter":
            
            G2.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            
    for i in range(R3):
        
        mode = str(rnd.choice(["mom","voter"]))
        G3.nodes[i]['mode'] = mode
        G3.nodes[i]['imp'] = 100
        
        if mode=="mom":
            
            G3.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            if G3.nodes[i]['pos']==1:
                
                G3.nodes[i]['buy'] = \
                float(rnd.choice(Phisto))
            else:
                G3.nodes[i]['buy'] = 0
            
        elif mode=="voter":
            
            G3.nodes[i]['pos'] = int(rnd.choice([1,-1]))
    
    for i in range(R4):
        
        mode = str(rnd.choice(["mom","voter"]))
        G4.nodes[i]['mode'] = mode
        G4.nodes[i]['imp'] = 1000
        
        if mode=="mom":
            
            G4.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            if G4.nodes[i]['pos']==1:
                
                G4.nodes[i]['buy'] = \
                float(rnd.choice(Phisto))
            else:
                G4.nodes[i]['buy'] = 0
            
        elif mode=="voter":
            
            G4.nodes[i]['pos'] = int(rnd.choice([1,-1]))
            
            
    G = nx.disjoint_union(G1, G2)
    G = nx.disjoint_union(G, G3) 
    G = nx.disjoint_union(G, G4) 
    
    p1 = int(0.1*R3)
    p2 = int(0.3*R3)
    p3 = int(0.2*R2)
    
    for i in range(p1):
        
        n1 = rnd.choice(np.arange(R1+R2,N))
        n2 = rnd.choice(np.arange(0,R1))
        G.add_edge(n1,n2)
        
    for i in range(p2):
        
        n1 = rnd.choice(np.arange(R1+R2,N))
        n2 = rnd.choice(np.arange(R1,R1+R2))
        G.add_edge(n1,n2)
        
    for i in range(p3):
        
        n1 = rnd.choice(np.arange(0,R1))
        n2 = rnd.choice(np.arange(R1,R1+R2))
        G.add_edge(n1,n2)    
    
    for i in range(R4):
        
        n1 = rnd.choice(np.arange(0,R1+R2+R3))
        G.add_edge(n1,i+R1+R2+R3)
    
    
    return G


def voter_factor(a,G):
    """
    Get the NN interaction factor for the network member a

    Parameters
    ----------
    a : The given network member an integer (0,N)
    G : The full network

    Returns
    -------
    sum1 : NN interaction factor
    
    """
    
    Si = G.nodes[a]['pos']
    neighs = list(G.neighbors(a))
    sum1 = 0
    
    if len(neighs)==0:
        sum1 = 1
    else:
        
        for j in neighs:
        
            sum1+=(1-Si*G.nodes[j]['pos'])
        
        sum1 = (1/(2*len(neighs)))*sum1
    
    return sum1

def P_states(Pcur,Ns,rng):
    """
    Generate the phase space for the price states

    Parameters
    ----------
    Pcur : Current price of the stock
    Ns : How many states we chose to have
    rng: Dynamic price range of the price states

    Returns
    -------
    State array
    """
    
    return np.linspace((1-rng)*Pcur,(1+rng)*Pcur,Ns)



def calc_MA_RSI(Phisto):
    """
    Calculate the Market Indicators (preferably only once before the move)

    Parameters
    ----------
    Phisto : Price history

    Returns
    -------
    MAq : Quarter length Market Average
    MAh : Half length Market Average
    MAf : Full length Market Average
    RSI : Relative Strength Index

    """
    
    MAq = MI.quart_len_MA(Phisto)
    MAh = MI.half_len_MA(Phisto)
    MAf = MI.full_len_MA(Phisto)
    RSI = MI.the_RSI(Phisto)
    
    return MAq,MAh,MAf,RSI


def get_Indicator_Decision(a,G,Phisto,MAq,MAh,MAf,RSI):
    """
    Obtain a decision array from 3 market indicators.
    Randomly selects one of the three Moving Averages (quarter, half, full),
    then appends an RSI decision and an MA slope decision.
    Always returns exactly 3 elements containing BUY, SELL, or HOLD.

    Parameters
    ----------
    a : The current node
    G : The full Graph
    Phisto : Price history
    MAq : Quarter lenght Mar ket Average
    MAh : Half lenght Mar ket Average
    MAf : Full lenght Mar ket Average
    RSI : Relative Strenght Index

    Returns
    -------
    An array holding the decisions (HOLD, SELL, BUY) len 1 up to 3

    """
    the_dec = []
    MAdec = ""
    #### Always pick one of the MA
    
    varname = rnd.choice(["MAq","MAh","MAf"])    

    if varname=="MAq":
        MAdec = MD.MA_check(a, G, Phisto, MAq)
        the_dec.append(MAdec)
        RSIdec = MD.RSI_check(a, G, Phisto, RSI)
        the_dec.append(RSIdec)
        MASdec = MD.MA_slope_check(a, G, Phisto, MAq)
        the_dec.append(MASdec)
    elif varname=="MAh":
        MAdec = MD.MA_check(a, G, Phisto, MAh)
        the_dec.append(MAdec)
        RSIdec = MD.RSI_check(a, G, Phisto, RSI)
        the_dec.append(RSIdec)
        MASdec = MD.MA_slope_check(a, G, Phisto, MAh)
        the_dec.append(MASdec)
    elif varname=="MAf":
        MAdec = MD.MA_check(a, G, Phisto, MAf)
        the_dec.append(MAdec)
        RSIdec = MD.RSI_check(a, G, Phisto, RSI)
        the_dec.append(RSIdec)
        MASdec = MD.MA_slope_check(a, G, Phisto, MAf)
        the_dec.append(MASdec)

    
    return np.array(the_dec)


def the_f_factor(dec_array):
    """
    From the decision array obtained by using method get_indicator_decision
    we obtain a probility to flip either to sell or buy
    for example ["HOLD","BUY"] gives p=0.5

    Parameters
    ----------
    dec_array : The decision array of node from MI's

    Returns
    -------
    prob : The probability factor to flip by Market analysis

    """
    prob = 0
    
    # Sell prob
    
    tot_ent = len(dec_array)
    
    sell_sum = np.sum(dec_array=="SELL")
    buy_sum = np.sum(dec_array=="BUY")
    
    if sell_sum!=0:
        prob = sell_sum/tot_ent
    elif buy_sum!=0:
        prob = buy_sum/tot_ent
    else:
        prob = 0.1

    return prob

def single_spin_move(a,G,Phisto,MAq,MAh,MAf,RSI):
    """
    Stochastic move for a single spin

    Parameters
    ----------
    a : Given spin member
    G : Full network
    Phisto : Stock price history
    MAq : Quarter length Market Average
    MAh : Half length Market Average
    MAf : Full length Market Average
    RSI : Relative Strength Index

    Returns
    -------
    SiRi : Impact factor for the price change

    """
    mode = G.nodes[a]['mode']
    
    SiRi = 0
    if mode=="random":
        
        Si = G.nodes[a]['pos']
        Rf = G.nodes[a]['imp']
        
        flip =str(rnd.choice(["yes","no"]))
        
        if Si==1:
            
            if flip=="yes":
                
                G.nodes[a]['pos'] = -1
                SiRi = -1*Rf
        elif Si==-1:
            if flip=="yes":
                
                G.nodes[a]['pos'] = 1
                SiRi = 1*Rf
    elif mode=="voter":
        
        Si = G.nodes[a]['pos']
        Rf = G.nodes[a]['imp']
        
        p1 = voter_factor(a, G)
        
        R = rnd.uniform(0,1)
        
        if Si==1:
        
            if p1>R:
                G.nodes[a]['pos'] = -1
                SiRi = -1*Rf
                
        elif Si==-1:
        
            if p1>R:
                G.nodes[a]['pos'] = 1
                SiRi = 1*Rf
                
    elif mode=="mom":
        
        Si = G.nodes[a]['pos']
        Rf = G.nodes[a]['imp']
        
        dec_array = get_Indicator_Decision(a,G,Phisto,MAq,MAh,MAf,RSI)
        p1 = the_f_factor(dec_array)
        R = rnd.uniform(0,1)
        
        if Si==1:
            
            if p1>R:
                G.nodes[a]['pos'] = -1
                G.nodes[a]['buy'] = 0
                SiRi = -1*Rf
        elif Si==-1:
            
            if p1>R:
                G.nodes[a]['pos'] = 1
                G.nodes[a]['buy'] = float(Phisto[-1])
                SiRi = 1*Rf
            
    
    
    
    return SiRi

def mult_spin_move(p,Phisto,G,MAq,MAh,MAf,RSI):
    """
    Move a fraction p of the spins at once

    Parameters
    ----------
    p : The fraction of network used for local move
    Phisto : Price history of the stock
    G : Full network
    MAq : Quarter length Market Average
    MAh : Half length Market Average
    MAf : Full length Market Average
    RSI : Relative Strength Index

    Returns
    -------
    SlRl : Total impact factor from the moves

    """
    N = len(G.nodes())
    Nspin = int(N*p)
    
    to_flip = rnd.choice(np.arange(0,N),Nspin, replace=False)
    
    SlRl = 0
    
    for i in to_flip:
        
        SiRi = single_spin_move(i,G,Phisto,MAq,MAh,MAf,RSI)
        SlRl += SiRi

    return SlRl

def single_transition(p,Phisto,G,alpha,Ns,rng):
    """
    Single time step transition of the price

    Parameters
    ----------
    p : The fraction of network used for local move
    Phisto : Price history of the stock
    G : Full network
    alpha : Distance scaling parameter between price states
    Ns : Number of candidate price states
    rng : Percentage range of dynamic price states

    Returns
    -------
    Phisto : New price history

    """
    
    MAq, MAh, MAf, RSI = calc_MA_RSI(Phisto)
    
    Pcur = np.copy(Phisto[-1])
    Pstates = P_states(Pcur, Ns, rng)
    SlRl = mult_spin_move(p,Phisto,G,MAq,MAh,MAf,RSI)

    if SlRl==0:
        
        Pnext = Pcur
        Phisto = np.append(Phisto,Pnext)
        
    elif SlRl>0:
        
        t_states = Pstates[Pstates>Pcur]
        t_rates = np.zeros(len(t_states))
        for j in range(1,len(t_rates)+1):
            
            rate1 = j**(-alpha)*np.log(SlRl*j)
            t_rates[j-1] = rate1
        lambda1 = np.sum(t_rates)
        R = rnd.uniform(0,1)*lambda1
        rate_sum = 0
        for i in range(len(t_states)-1,-1,-1):
            
            rate_sum += t_rates[i]
            if rate_sum>R:
                
                Pnext = t_states[i]
                Phisto = np.append(Phisto,Pnext)
                break
    elif SlRl<0:

        t_states = Pstates[Pstates<Pcur]
        t_rates = np.zeros(len(t_states))
        for j in range(len(t_rates),0,-1):
            
            rate1 = j**(-alpha)*np.log(-SlRl*j)
            t_rates[len(t_rates)-j] = rate1
        lambda1 = np.sum(t_rates)
        R = rnd.uniform(0,1)*lambda1
        rate_sum = 0
        
        for i in range(len(t_rates)):
            
            rate_sum += t_rates[i]
            if rate_sum>R:
                
                Pnext = t_states[i]
                Phisto = np.append(Phisto,Pnext)
                break
    
    return Phisto
        


        
            
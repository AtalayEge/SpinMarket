"""

Market Indicator Decision Making Modules

By:
    Atalay Ege

"""

import numpy as np


def RSI_check(a, G, Phisto, RSI):
    """
    Make an RSI check on the current price to specify the position
    of the node a in graph G.

    Parameters
    ----------
    a : Current node
    G : The graph
    Phisto : Current historical data of the commodity
    RSI : Current RSI from Phisto

    Returns
    -------
    Either "HOLD", "SELL", or "BUY" to indicate the opinion change of a

    """
    Si = G.nodes[a]['pos']

    # Only "mom" mode nodes have 'buy' attribute - check before accessing
    if 'buy' not in G.nodes[a]:
        # For non-mom nodes, use standard RSI thresholds without buy price comparison
        RSI_t = float(RSI[-1])
        if Si == 1:
            if RSI_t > 70:
                return "SELL"
            else:
                return "HOLD"
        else:  # Si == -1
            if RSI_t < 30:
                return "BUY"
            else:
                return "HOLD"

    Pbuy = G.nodes[a]['buy']
    Pcur = float(Phisto[-1])
    RSI_t = float(RSI[-1])

    if Si==1:
       # Handle division by zero if Pbuy=0
       if Pbuy == 0:
           # Can't calculate change from 0, use RSI only
           if RSI_t > 70:
               return "SELL"
           elif RSI_t < 30:
               return "HOLD"
           else:
               return "HOLD"

       ch = (Pcur-Pbuy)/Pbuy
       
       # Losing case
       
       if ch<0:
           
           if RSI_t>70:
               
               return "SELL"
           
           elif RSI_t<30:
               
               return "HOLD"
           
           else:

               u2 = np.random.choice(["HOLD","BUY"],1)[0]
               return str(u2)

       elif ch>0:
           
           p1 = get_sell_prob(0.01,abs(ch))
           
           
           R = np.random.uniform(0,1)
           
           if p1>R:
               
               return "SELL"
           
           else:

               return "HOLD"

       else:  # ch == 0 (price unchanged from buy price)
           return "HOLD"

    elif Si==-1:
        
        if RSI_t>70:
            
            return "HOLD"
        
        elif RSI_t<30:
            
            return "BUY"
        
        else:
            
            u2 = np.random.choice(["HOLD","BUY"],1)[0]
            return str(u2)
        

def MA_check(a,G,Phisto,MAdata):
    """
    Do the Market Average check from a given MA data for the node a in G

    Parameters
    ----------
    a : The selected node
    G : The Grapah
    Phisto : Price history.
    MAdata : Given MA data

    Returns
    -------
    Position dependent on the MA data HOLD SELL or BUY

    """
    Si = G.nodes[a]['pos']

    # Only "mom" mode nodes have 'buy' attribute - check before accessing
    if 'buy' not in G.nodes[a]:
        # For non-mom nodes, use standard MA comparison without buy price
        MA_t = float(MAdata[-1])
        Pcur = float(Phisto[-1])
        if Si == 1:
            if MA_t > Pcur:
                return "SELL"
            else:
                return "HOLD"
        else:  # Si == -1
            if MA_t < Pcur:
                return "BUY"
            else:
                return "HOLD"

    Pbuy = G.nodes[a]['buy']
    MA_t = float(MAdata[-1])
    Pcur = float(Phisto[-1])

    if Si==1:
        # Handle division by zero if Pbuy=0
        if Pbuy == 0:
            # Can't calculate change from 0, use MA only
            if MA_t > Pcur:
                return "SELL"
            else:
                return "HOLD"

        ch = (Pcur-Pbuy)/Pbuy
        # Losing case
        
        if ch<0:
            
            if MA_t>Pcur:
                
                return "SELL"
            
            elif MA_t<Pcur:

                return "HOLD"

            else:  # MA_t == Pcur
                return "HOLD"

        elif ch>0:
            
            p1 = get_sell_prob(0.01,abs(ch))
            
            R = np.random.uniform(0,1)
            
            if p1>R:
                
                return "SELL"
            
            else:

                return "HOLD"

        else:  # ch == 0
            return "HOLD"


    elif Si==-1:
        
        if MA_t>Pcur:
            
            return "HOLD"
        
        elif MA_t<Pcur:

            return "BUY"

        else:  # MA_t == Pcur
            return "HOLD"


def MA_slope_check(a,G,Phisto,MAdata):
    """
    Get the decision of node a from G from the MA slope

    Parameters
    ----------
    a : The node
    G : The Graph
    Phisto : Price history
    MAdata : The given MA data

    Returns
    -------
    The new position of the node a HOLD, BUY, or SELL

    """
    Si = G.nodes[a]['pos']

    # Only "mom" mode nodes have 'buy' attribute - check before accessing
    if 'buy' not in G.nodes[a]:
        # For non-mom nodes, use standard MA slope comparison without buy price
        MA_t = MAdata[-1]
        MA_t_1 = MAdata[-2]
        slope = float(MA_t - MA_t_1)
        if Si == 1:
            if slope < 0:
                return "SELL"
            else:
                return "HOLD"
        else:  # Si == -1
            if slope > 0:
                return "BUY"
            else:
                return "HOLD"

    Pbuy = G.nodes[a]['buy']
    MA_t = MAdata[-1]
    MA_t_1 = MAdata[-2]
    Pcur = float(Phisto[-1])

    slope = float(MA_t-MA_t_1)

    if Si==1:
        # Handle division by zero if Pbuy=0
        if Pbuy == 0:
            # Can't calculate change from 0, use slope only
            if slope < 0:
                return "SELL"
            else:
                return "HOLD"

        ch = (Pcur-Pbuy)/Pbuy
        
        # Losing case
        if ch<0:
            
            if slope<0:
                
                return "SELL"
            
            elif slope>0:

                return "HOLD"

            else:  # slope == 0
                return "HOLD"

        elif ch>0:
            
            p1 = get_sell_prob(0.01,abs(ch))
            
            R = np.random.uniform(0,1)
            
            if p1>R:
                
                return "SELL"
            
            else:

                return "HOLD"

        else:  # ch == 0
            return "HOLD"

    elif Si==-1:
        
        if slope<0:
            
            return "HOLD"
        
        elif slope>0:

            return "BUY"

        else:  # slope == 0
            return "HOLD"


def get_sell_prob(up_lim,val):
    # Handle edge case: if up_lim is 0, return 0 probability
    if up_lim == 0:
        return 0.0

    lambda1 = (4/3)*(1/up_lim**(4/3))

    x = np.linspace(0,up_lim,1000)
    
    delta = x[1]-x[0]
    
    x2 = x[x<val]
    
    x3 = lambda1*x2**(1/3)
    
    prob = np.sum(delta*x3)
    
    return float(prob)
    
    
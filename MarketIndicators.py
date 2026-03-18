"""

Market Indicators

Pull form here to use in main script decisions

By:
    Atalay Ege
    
"""

import numpy as np
import pandas as pd



def half_len_MA(Phisto):
    """
    Get the moving average from half of the price history

    Parameters
    ----------
    Phisto : The price history

    Returns
    -------
    smt_dat : Smoothed Market Average data

    """
    
    phisto2 = Phisto[int(len(Phisto)/2):]
    
    df1 = pd.DataFrame({"A":phisto2})

    smt_dat = df1.ewm(alpha=0.01).mean()

    smt_dat = smt_dat.to_numpy()[:,0]
    
    return smt_dat

def quart_len_MA(Phisto):
    """
    Get the moving average from quarter of the price history

    Parameters
    ----------
    Phisto : The price history

    Returns
    -------
    smt_dat : Smoothed Market Average data

    """
    # NOTE: len(Phisto)/(4/3) = len(Phisto)*0.75, giving last 25% of data
    # This is correct for quarter length MA
    phisto2 = Phisto[int(len(Phisto)/(4/3)):]
    
    df1 = pd.DataFrame({"A":phisto2})

    smt_dat = df1.ewm(alpha=0.01).mean()

    smt_dat = smt_dat.to_numpy()[:,0]
    
    return smt_dat

def full_len_MA(Phisto):
    """
    Get the moving average from full of the price history

    Parameters
    ----------
    Phisto : The price history

    Returns
    -------
    smt_dat : Smoothed Market Average data

    """
    
    phisto2 = Phisto
    
    df1 = pd.DataFrame({"A":phisto2})

    smt_dat = df1.ewm(alpha=0.01).mean()

    smt_dat = smt_dat.to_numpy()[:,0]
    
    return smt_dat

def the_RSI(Phisto):
    """
    Get the RSI projection from the full history data

    Parameters
    ----------
    Phisto : The price history
    Returns
    -------
    RSI : The RSI data to be used

    """
    
    Us = np.zeros(len(Phisto)-1)
    Ds = np.zeros(len(Phisto)-1)
    
    for i in range(len(Phisto)-1):

        delta = Phisto[i+1]-Phisto[i]

        if delta>0:

            Us[i] = delta
            Ds[i] = 0
        elif delta<0:
            Us[i] = 0
            Ds[i] = -delta
        # When delta==0, both Us[i] and Ds[i] remain 0 (no change in price)

    df1 = pd.DataFrame({"A":Us})
    df2 = pd.DataFrame({"A":Ds})

    smt_Us = df1.ewm(alpha=1/10).mean()
    smt_Ds = df2.ewm(alpha=1/10).mean()

    smt_Us = smt_Us.to_numpy()[:,0]
    smt_Ds = smt_Ds.to_numpy()[:,0]

    # Handle edge cases for RSI calculation:
    # - If smt_Ds = 0 (no losses): RSI = 100 (maximum overbought)
    # - If smt_Us = 0 (no gains): RSI = 0 (maximum oversold)
    # - If both = 0: RSI = 50 (neutral)

    RSI = np.zeros(len(smt_Us))

    for i in range(len(smt_Us)):
        if smt_Ds[i] == 0 and smt_Us[i] == 0:
            # No movement at all - neutral RSI
            RSI[i] = 50
        elif smt_Ds[i] == 0:
            # No losses - maximum RSI (overbought)
            RSI[i] = 100
        elif smt_Us[i] == 0:
            # No gains - minimum RSI (oversold)
            RSI[i] = 0
        else:
            # Normal RSI calculation
            Rs = smt_Us[i] / smt_Ds[i]
            RSI[i] = 100 - (100 / (1 + Rs))
    
    return RSI



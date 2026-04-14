import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BAC = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\BAC.pkl")
C = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\C.pkl")
GS = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\GS.pkl")
JPM = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\JPM.pkl")
MS = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\MS.pkl")
WFC = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\WFC.pkl")
bank_stocks = pd.read_pickle(filepath_or_buffer=r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\fetched data files\bank_stocks.pkl")
tickers = ['BAC', 'C', 'GS', 'JPM', 'MS', 'WFC']

# print(bank_stocks['JPM','Open'])
# print(bank_stocks.info())
#<class 'pandas.core.frame.DataFrame'>
# DatetimeIndex: 2517 entries, 2006-01-03 to 2015-12-31
# Data columns (total 30 columns):
#  #   Column         Non-Null Count  Dtype
# ---  ------         --------------  -----
#  0   (BAC, Open)    2517 non-null   float64
#  1   (BAC, High)    2517 non-null   float64
#  2   (BAC, Low)     2517 non-null   float64
#  3   (BAC, Close)   2517 non-null   float64
#  4   (BAC, Volume)  2517 non-null   float64
#  5   (C, Open)      2517 non-null   float64
#  6   (C, High)      2517 non-null   float64
#  7   (C, Low)       2517 non-null   float64
#  8   (C, Close)     2517 non-null   float64
#  9   (C, Volume)    2517 non-null   float64
#  10  (GS, Open)     2517 non-null   float64
#  11  (GS, High)     2517 non-null   float64
#  12  (GS, Low)      2517 non-null   float64
#  13  (GS, Close)    2517 non-null   float64
#  14  (GS, Volume)   2517 non-null   float64
#  15  (JPM, Open)    2517 non-null   float64
#  16  (JPM, High)    2517 non-null   float64
#  17  (JPM, Low)     2517 non-null   float64
#  18  (JPM, Close)   2517 non-null   float64
#  19  (JPM, Volume)  2517 non-null   float64
#  20  (MS, Open)     2516 non-null   float64
#  21  (MS, High)     2516 non-null   float64
#  22  (MS, Low)      2516 non-null   float64
#  23  (MS, Close)    2516 non-null   float64
#  24  (MS, Volume)   2516 non-null   float64
#  25  (WFC, Open)    2517 non-null   float64
#  26  (WFC, High)    2517 non-null   float64
#  27  (WFC, Low)     2517 non-null   float64
#  28  (WFC, Close)   2517 non-null   float64
#  29  (WFC, Volume)  2517 non-null   float64
# dtypes: float64(30)
# memory usage: 609.6 KB

# some data fetching :
# opens = bank_stocks.xs(key="Open",level="Stock Info",axis=1).max()
# closes = bank_stocks.xs(key="Close",level="Stock Info",axis=1).max()
# oc = pd.concat(objs=(opens,closes),axis=1)
# print(oc)

returns = pd.DataFrame()

for ticker in  tickers :
    returns[ticker+" returns"]= bank_stocks[ticker]['Close'].pct_change()
print(returns.head(5))

sns.set_style(style="darkgrid")
sns.pairplot(returns[1:])
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\pairPlotsOfReturns")

print(returns.idxmin())
print(returns.idxmax())
print(returns.std())

returns = returns.reset_index(drop=False).rename(columns={"index":"Date"})
print(returns)
returns['year'] = returns["Date"].apply(lambda date : date.year)
x = returns[returns["year"]==2015]
print(x.std().drop(["year",'Date']))
sns.displot(data=returns[returns["year"]==2008]['C returns'],color='red',kind='kde')
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\displotOfReturns2008")


x=bank_stocks.xs(key="Close",level="Stock Info",axis=1)

plt.figure(figsize=(12,6))
for i in tickers :
    x[i].plot(figsize=(12,4),label=i)
plt.legend()
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\lineplotOfClose")


bank_stocks_close = bank_stocks.xs(key="Close",level="Stock Info",axis=1).reset_index(drop=False).rename(columns={"index":"Date"})
bank_stocks_close['year'] =  bank_stocks_close['Date'].apply(lambda date : date.year)

plt.figure(figsize=(12,6))
bank_stocks_close[bank_stocks_close['year']==2008]['BAC'].rolling(window=30).mean().plot(label="30 day average")
bank_stocks_close[bank_stocks_close['year']==2008]['BAC'].plot(label="BAC close",color="green")
plt.legend()
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\averageLineOfClose2008")


sns.heatmap(data=x.corr(),annot=True)
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\heatmapOfClose")


sns.clustermap(data=x.corr())
# plt.savefig(r"C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\results analytics\clusterOfClose")

plt.show()
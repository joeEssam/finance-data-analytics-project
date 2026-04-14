import pandas_datareader as pdr
import pandas as pd
import datetime as dt


start = dt.date(2006,1,1)
end = dt.date(2016,1,1)

# getting the data :
BAC = pdr.data.DataReader("BAC",'stooq',start,end)
C = pdr.data.DataReader("C",'stooq',start,end)
GS = pdr.data.DataReader("GS",'stooq',start,end)
JPM = pdr.data.DataReader("JPM",'stooq',start,end)
MS = pdr.data.DataReader("MS",'stooq',start,end)
WFC = pdr.data.DataReader("WFC",'stooq',start,end)
# df = pd.read_pickle(filepath_or_buffer=r'C:\Users\johnv\OneDrive\Documents\my python projects\finance data analytics project\all_banks.pkl')

# setting the data :
tickers = ['BAC', 'C', 'GS', 'JPM', 'MS', 'WFC']
bank_stocks = pd.concat(objs=[BAC, C, GS, JPM, MS, WFC],keys=tickers,axis=1)
bank_stocks.columns.names = ['Bank Ticker','Stock Info']

#  saving data
for i in [(BAC,"BAC"),(C,'C'),(GS,'GS'),(JPM,'JPM'),(MS,'MS'),(WFC,'WFC'),(bank_stocks,'bank_stocks')] :
    pd.to_pickle(obj=i[0],filepath_or_buffer=f"C:\\Users\\johnv\\OneDrive\\Documents\\my python projects\\finance data analytics project\\fetched data files\\{i[1]}.pkl")
# Finance Data Analytics Project

A comprehensive financial analysis project analyzing historical stock market data for six major US banks (Bank of America, Citigroup, Goldman Sachs, JPMorgan Chase, Morgan Stanley, and Wells Fargo). It was a training project I worked on before and the notebooks are not mine , they are writen by the instructors of the course

## Project Overview

This project fetches, processes, and analyzes historical stock data spanning from 2006 to 2015, with particular focus on the 2008 financial crisis. The analysis includes statistical metrics, correlation analysis, trend visualization, and risk assessment through returns analysis.

## Features

- **Data Fetching**: Automated retrieval of historical stock data using the Stooq data source
- **Returns Analysis**: Calculation and visualization of daily percentage returns across all banks
- **Correlation Analysis**: Heatmaps and clustermaps to identify relationships between bank stocks
- **Time-Series Analysis**: Rolling averages and comparative analysis during key financial periods
- **Risk Metrics**: Standard deviation calculations for returns and volatility assessment
- **Comprehensive Visualizations**: Pair plots, distribution plots, line plots, and heatmaps

## Analyzed Banks

| Ticker | Bank |
|--------|------|
| BAC | Bank of America |
| C | Citigroup |
| GS | Goldman Sachs |
| JPM | JPMorgan Chase |
| MS | Morgan Stanley |
| WFC | Wells Fargo |

## Project Structure

```
finance-data-analytics-project/
├── main.py                          # Primary analysis and visualization script
├── fetching_data.py                 # Data fetching and preprocessing script
├── 03-Finance Project.ipynb         # Jupyter notebook with analysis workflow
├── 04-Finance Project - Solutions.ipynb # Solutions notebook
├── fetched data files/              # Directory containing pickled data files
│   ├── BAC.pkl
│   ├── C.pkl
│   ├── GS.pkl
│   ├── JPM.pkl
│   ├── MS.pkl
│   ├── WFC.pkl
│   └── bank_stocks.pkl
└── results analytics/               # Output directory for generated visualizations
```

## Requirements

- Python 3.14+
- pandas 2.2+
- numpy 2.2+
- matplotlib 3.10+
- seaborn 0.13+
- pandas-datareader 0.10+

## Installation

1. **Clone or download the project**

2. **Set up a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install individually:
   ```bash
   pip install pandas numpy matplotlib seaborn pandas-datareader
   ```

## Usage

### Fetching Data

To fetch the latest stock data from Stooq:

```bash
python fetching_data.py
```

This script will:
- Download historical data for all six banks (2006-2016)
- Create a consolidated DataFrame with multi-index columns
- Save individual and combined data as pickle files

**Note**: Update the `start` and `end` date variables in `fetching_data.py` to change the data range.

### Running Analysis

To execute the main analysis and generate visualizations:

```bash
python main.py
```

This will:
- Load the pickled data files
- Calculate daily returns for each bank
- Generate pair plots of returns
- Compute statistical metrics (min, max, standard deviation)
- Create visualizations of closing prices, rolling averages, and correlations
- Display all plots

### Interactive Notebook Analysis

Open either Jupyter notebook for step-by-step analysis:

```bash
jupyter notebook 03-Finance Project.ipynb
```

## Key Analyses

### Returns Analysis
- Daily percentage change calculations
- Pair plots to identify relationships between bank returns
- Distribution analysis for specific periods (e.g., 2008 crisis)

### Statistical Metrics
- Min/max returns per ticker
- Standard deviation (volatility) by year
- Focused analysis on 2015 and 2008 data

### Correlation & Trend Analysis
- Correlation matrices and heatmaps
- Hierarchical clustering of stock correlations
- Rolling 30-day averages during 2008 for trend identification

### Price Movements
- Historical closing price trends
- Year-over-year comparisons
- Visual identification of market periods

## Data Format

Data is stored in a multi-index DataFrame with the following structure:

```
Columns: (Bank Ticker, Stock Info)
         (BAC, Open), (BAC, High), (BAC, Low), (BAC, Close), (BAC, Volume),
         (C, Open), (C, High), ...
         ...

Index: DatetimeIndex (2006-01-03 to 2015-12-31)
Rows: 2,517 trading days
```

## Output

Visualizations are saved in the `results analytics/` directory:
- `pairPlotsOfReturns` - Scatter matrix of returns
- `displotOfReturns2008` - Distribution plot of 2008 Citigroup returns
- `lineplotOfClose` - Historical closing prices
- `averageLineOfClose2008` - 30-day rolling average during 2008
- `heatmapOfClose` - Correlation heatmap
- `clusterOfClose` - Hierarchical clustering heatmap

## Key Findings & Observations

- Notable correlation patterns between large financial institutions
- High volatility during the 2008 financial crisis
- Bank of America's significant closing price movement
- Connected risk profiles during systemic financial events

## Notes

- File paths in the scripts are currently hardcoded; update them to your local paths
- The project uses the 'stooq' data source which may require internet connectivity
- Pickle files are used for data caching to avoid repeated API calls
- Some plot saving functionality is commented out; uncomment `plt.savefig()` calls to save outputs

## Future Enhancements

- [ ] Parameterize file paths for portability
- [ ] Add command-line arguments for date range selection
- [ ] Implement additional risk metrics (Sharpe ratio, Value at Risk)
- [ ] Add regression analysis and predictive modeling
- [ ] Create interactive visualizations with Plotly
- [ ] Add unit tests for data processing functions
- [ ] Generate automated report documents

## Author

Created as a comprehensive financial data analysis project

## License

[Add your license information here]

## Disclaimer

This project is for educational purposes. Historical analysis does not guarantee future performance. Always consult with financial professionals before making investment decisions.

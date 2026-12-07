# H&M Merchandising Review: what to stock deep, where to sell it, and who to keep

A merchandising case study on H&M's public sales data (Kaggle, *H&M Personalized Fashion Recommendations*): 31.8 million items bought by 1.36 million customers between September 2018 and September 2020. It answers three questions a category or store manager would ask:

1. Which product types should be stocked in depth all year, and which rotated by season?
2. How do online and in-store shoppers differ, and what should stores carry as a result?
3. Which customers drive sales, and how do club members and newsletter subscribers compare?

**[Open the analysis notebook](notebooks/hm_merchandising_analysis.ipynb)** | **[Read the one-page recommendation memo](MEMO.md)**

## Key findings

| Question | Finding |
|---|---|
| Basics vs seasonal | 11 core basic product types are 39% of units and barely move month to month. 16 seasonal types are 51% of units, and their monthly pattern repeats year on year (correlation 0.79-0.99). |
| Colour | Black is 34% of all units and steady all year. White peaks in June; red and grey in November. Brown's pattern reversed between years, so it behaves like a trend colour. |
| Store vs online | Stores sell 2-5x more socks, tights, earrings and belts than online does. Online sells 2.3-2.8x more swimwear. Friday and Saturday take 40% of store items. |
| Age | Customers aged 30-39 buy 75% of items online, against 58% for teens and 64% for over-60s. |
| Customers (RFM) | 19% of customers (Champions) bring 60% of 12-month spend; 27% have bought nothing in a year. |
| Club and newsletter | Active club members spend 4.4x more per customer than incomplete "pre-created" accounts. Newsletter subscribers spend 41% more. |

![Merchandising roles](outputs/figures/1_merchandising_roles.png)

![Seasonal calendar](outputs/figures/2_seasonal_calendar.png)

![Channels](outputs/figures/3_channels.png)

![RFM segments](outputs/figures/4_rfm_segments.png)

## What the notebook covers

1. **Setup and data loading:** 31.8M transactions kept as small integer codes so they fit in memory.
2. **Data checks:** integrity checks, and proof of which channel code is the store. Code 1 drops to zero during the April 2020 closures.
3. **Seasonality:** each product type's monthly share of sales, its seasonality, peak month and year-on-year repeatability, and the merchandising role these give it.
4. **Colours:** the same method applied to colour.
5. **Online vs in-store:** buying by age, customer channel habit, weekday, price per item, and which products sell more in stores.
6. **RFM segments:** recency, frequency and spend over the last 12 months, scored by quintile and turned into named segments.
7. **Club, newsletter and omnichannel customers:** spend and loyalty compared across groups.
8. **Recommendations and limitations.**

**How merchandising roles work.** Each product type gets two measures:
- **Seasonality:** how much its share of monthly sales moves through the year.
- **Repeatability:** whether year 2's monthly pattern matches year 1's.

Low seasonality makes a type a **core basic** (stock in depth). High seasonality with a repeating pattern makes it **planned seasonal** (rotate on a calendar). High seasonality that doesn't repeat makes it **trend-led** (buy shallow). Using share of sales rather than raw units keeps the 2020 store closures from distorting the seasonal pattern.

## Data notes and limitations

- **Channel coding is inferred.** H&M does not document it, but code 1 drops to zero in April 2020, when stores closed, so code 1 is store and code 2 is online.
- **Prices are scaled by H&M,** so spend appears in index units and percentages, not currency.
- **Store sales appear only for identified customers,** so online's 70% share overstates H&M's real channel mix.
- **Year 2 includes the 2020 store closures.** Seasonality uses share of monthly sales, and channel comparisons use the year before the closures (Oct 2018 - Sep 2019).
- **The club and omnichannel gaps are associations, not causes.** Engaged customers may simply join and visit more, so each recommendation should be tested against a control group.

## Run it yourself

```bash
pip install -r requirements.txt
# Download articles.csv, customers.csv and transactions_train.csv from
# https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations/data
python tools/compact.py "path/to/folder/with/the/csvs"   # one-time conversion, about 2 minutes
jupyter notebook notebooks/hm_merchandising_analysis.ipynb
```

`tools/compact.py` shrinks the 3.5 GB transactions file to about 170 MB by replacing the 64-character customer IDs with integers, so the notebook runs on a normal laptop.

## Credits

The data exploration was guided by [rajeshsharma98/Personalized_Fashion_Recommendation](https://github.com/rajeshsharma98/Personalized_Fashion_Recommendation), [lucianod28's H&M analysis](https://lucianod28.github.io/Ada-project/Seasonality) and [obrunet's H&M EDA](https://obrunet.github.io/recommendation%20system/hm_personalized_fashion_eda). Data: H&M Group via Kaggle.

# Merchandising review: what to stock deep, where to sell it, and who to keep

**To:** Category and Store Operations Managers (case exercise)  **From:** Divyansh Sahu  **Data:** H&M, 31.8M items bought by 1.36M customers, Sep 2018 - Sep 2020

## Recommendation 1: Split the range into "always in depth" and "on a calendar"

Each product type was measured by its share of monthly sales, and checked for whether the same pattern returned in both years.

- **Core basics, keep in depth all year.** 11 product types (trousers, blouses, tops, bras, underwear, skirts, shirts) make up **39% of units**, and their monthly share moves by less than 25%. Black alone is **34% of all units** and steady. These belong on a never-out-of-stock list with fixed depth and automatic replenishment.
- **Planned seasonal lines, rotate on a fixed calendar.** 16 product types make up **51% of units**, and their monthly pattern repeats year on year (correlation 0.79-0.99), so buys and floor space can be planned a season ahead.
  - Shorts peak at **2.5x** their average share in June and fall to 0.2-0.3x from September to February.
  - Swimwear peaks at 2.0x in May-June.
  - Sweaters run 1.7-2.0x from September to December, and drop to 0.2-0.3x in summer.
  - **Suggested calendar:** summer lines in from April and out by the end of August; knitwear and jackets in from September and out by April.
- **Trend-led items, buy shallow and reorder on sell-through.** Brown, lilac and blazers show seasonal swings that don't repeat. Brown's pattern even reversed between the two years (correlation -0.6).

## Recommendation 2: Assort stores for what customers buy in stores

Comparing each product type's share of store sales with its share of online sales (Oct 2018 - Sep 2019, before store closures):

- **Stores sell 2-5x more small add-ons.** Socks are **4.7x**, tights 4.0x, earrings 2.5x and belts 2.1x their online share, and underwear and shirts 1.8x. Keep these in depth near tills and fitting rooms, where they are impulse and top-up buys.
- **Swimwear sells 2.3-2.8x more online, and boots 2.7x.** Carry a narrower size range in stores and the full range online with in-store pickup.
- **Staff and replenish for the weekend.** Friday and Saturday take **40%** of store items, and Sunday only 9%. Online demand is flat through the week.
- **Teens and over-60s are the most store-reliant.** 58% and 64% of their items are bought online, against 75% for customers aged 30-39.

## Recommendation 3: Grow the customers who already spend

RFM segmentation of the last 12 months shows that **19% of customers (Champions) bring 60% of spend**, while **27%** have bought nothing in a year.

- **Finish incomplete memberships.** 92,600 "pre-created" club accounts buy almost only online (99.6% of items). They spend **4.4x less** per customer than active members and 57% have lapsed. A prompt at checkout to complete the sign-up costs little.
- **Win back customers before they lapse.** 8,270 customers who spend almost like Champions haven't bought for about 5 months, and 126,700 more are "at risk". Target both with personalised offers now.
- **Test omnichannel nudges.** Customers who buy both online and in store are **32% of buyers but 58% of spend**. Even with two or more visits, they spend 42% more than online-only customers. In-store returns and pickup are natural ways to bring online-only customers into stores.

**Caveat:** the member, newsletter and omnichannel gaps are associations. Engaged customers may simply join, subscribe and visit more. Run each action against a control group before scaling it.

## About the data

- **Channel coding:** H&M does not document which channel code is which. Code 1 drops to zero in April 2020, when stores closed, so code 1 is store and code 2 is online.
- **Prices are scaled,** so spend is shown in index units and percentages, not currency.
- **Store sales appear only for identified customers,** so online's 70% share overstates H&M's real mix.
- **The second year includes the 2020 store closures.** Seasonality uses each category's share of monthly sales to limit this effect, and channel comparisons use the year before the closures.

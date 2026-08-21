# Practice Tasks

Do these yourself after getting the project running.

## Python / Pandas

1. Find the top 5 categories by profit.
2. Calculate average discount by category.
3. Find customers whose total spend is above the 90th percentile.
4. Calculate monthly order growth.
5. Find products with high revenue but low profit margin.
6. Find the city with the highest average order value.
7. Calculate returning customer percentage.
8. Identify orders with delivery days above the 95th percentile.

## SQL

1. Write a CTE for monthly revenue.
2. Use `LAG()` to calculate MoM growth.
3. Use `RANK()` to rank products within each category.
4. Find the second-highest customer by revenue in each state.
5. Find customers who purchased from at least 3 categories.
6. Find the top 3 products per category.
7. Calculate cancellation rate by state.
8. Find suppliers whose average product margin is below the overall average.

## FastAPI

1. Add `/sales/category`.
2. Add `/sales/state`.
3. Add pagination to `/customers/top`.
4. Add a date filter to `/sales/monthly`.
5. Add `/products/{product_id}`.
6. Return HTTP 404 for unknown products.
7. Add Pydantic response models.
8. Add API tests.

## Enterprise enhancements

1. Add Docker.
2. Add GitHub Actions.
3. Add incremental loading.
4. Add database indexes and compare query execution plans.
5. Add authentication.
6. Add structured logging.
7. Add a scheduled ETL job.
8. Add API caching.

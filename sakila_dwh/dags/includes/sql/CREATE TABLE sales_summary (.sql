CREATE TABLE sales_summary (
    CHANNEL_NAME VARCHAR(20),
    PRODUCT_CATEGORY VARCHAR(50),
    TRANSACTION_DATE DATE,
    DOLLAR_SALES decimal(10,2),
    UNIT_SALES int,
    DOLLAR_COST decimal(8,2)
);

INSERT INTO dbo.sales_summary(
    CHANNEL_NAME, PRODUCT_CATEGORY, TRANSACTION_DATE,
    DOLLAR_SALES, UNIT_SALES, DOLLAR_COST
)
SELECT
    c.CHANNEL_DESC                                 AS CHANNEL_NAME,
    p.PROD_CATEGORY                                AS PRODUCT_CATEGORY,
    t.TIME_ID                                      AS TRANSACTION_DATE,
    SUM(s.AMOUNT_SOLD)                             AS DOLLAR_SALES,
    SUM(s.QUANTITY_SOLD)                           AS UNIT_SALES,
    SUM(p.PROD_MIN_PRICE * s.QUANTITY_SOLD)        AS DOLLAR_COST
FROM [IST302].dbo.SALES     AS s
JOIN [IST302].dbo.PRODUCTS  AS p ON p.PROD_ID   = s.PROD_ID
JOIN [IST302].dbo.CHANNELS  AS c ON c.CHANNEL_ID = s.CHANNEL_ID
JOIN [IST302].dbo.TIMES     AS t ON t.TIME_ID   = s.TIME_ID
WHERE
    t.TIME_ID >= CONVERT(date, '1998-01-01')  -- inclusive start
    AND t.TIME_ID <  CONVERT(date, '1999-01-01')  -- exclusive end (covers 12/31/1998)
GROUP BY
    c.CHANNEL_DESC,
    p.PROD_CATEGORY,
    t.TIME_ID;
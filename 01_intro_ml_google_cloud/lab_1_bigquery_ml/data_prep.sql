-- All of the queries are standardSQL

CREATE SCHEMA project_id.bqml_lab; -- Schema is the technical name for dataset

-- Big Query
-- Training data: Collected from 20160801 to 20170631
CREATE OR REPLACE VIEW project_id.bqml_lab.training_data AS (
    SELECT
    IF(totals.transactions IS NULL, 0, 1) AS label,
    IFNULL(device.operatingSystem, "") AS os,
    device.isMobile AS is_mobile,
    IFNULL(geoNetwork.country, "") AS country,
    IFNULL(totals.pageviews, 0) AS pageviews
    FROM
    `bigquery-public-data.google_analytics_sample.ga_sessions_*`
    WHERE
    _TABLE_SUFFIX BETWEEN '20160801' AND '20170631'
    LIMIT 10000
);

-- Test data: Data from July
CREATE OR REPLACE VIEW project_id.bqml_lab.july_data AS (
    SELECT
    IF(totals.transactions IS NULL, 0, 1) AS label,
    IFNULL(device.operatingSystem, "") AS os,
    device.isMobile AS is_mobile,
    IFNULL(geoNetwork.country, "") AS country,
    IFNULL(totals.pageviews, 0) AS pageviews
    FROM
    `bigquery-public-data.google_analytics_sample.ga_sessions_*`
    WHERE
    _TABLE_SUFFIX BETWEEN '20170701' AND '20170801'
    LIMIT 10000
);


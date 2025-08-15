  -- Big Query ML

  -- TRAINING
CREATE OR REPLACE MODEL
  `bqml_lab.sample_model` OPTIONS(model_type='logistic_reg') AS
SELECT
  *
FROM
  `bqml_lab.training_data`;


  -- EVALUATION
SELECT
  *
FROM
  ml.EVALUATE(MODEL `bqml_lab.sample_model`);


  -- INFERENCE
  -- Predict purchases per country
SELECT
  country,
  SUM(predicted_label) AS total_predicted_purchases
FROM
  ml.PREDICT(MODEL `bqml_lab.sample_model`,
    (
    SELECT
      *
    FROM
      `bqml_lab.july_data`))
GROUP BY
  country
ORDER BY
  total_predicted_purchases DESC
LIMIT
  10;

  -- Predict purchases per user
SELECT
  country,
  SUM(predicted_label) AS total_predicted_purchases
FROM
  ml.PREDICT(MODEL `bqml_lab.sample_model`,
    (
    SELECT
      *
    FROM
      `bqml_lab.july_data`))
GROUP BY
  country
ORDER BY
  total_predicted_purchases DESC
LIMIT
  10;
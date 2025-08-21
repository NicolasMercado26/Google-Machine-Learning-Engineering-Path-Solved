# For more documentation about the aiplatform open this link:
# https://cloud.google.com/python/docs/reference/aiplatform/latest/summary_overview

from google.cloud import aiplatform
from google.cloud.aiplatform import training_jobs

aiplatform.init(
    project='my-project', # modify to use you own project name
    location='us-central1',
    experiment='loan-risk-experiment'
)

dataset = aiplatform.TabularDataset.create(
    display_name = "LoanRisk",
    gcs_source=['gs://spls/cbl455/loan_risk.csv']
)

job = training_jobs.AutoMLTabularTrainingJob( 
    display_name="loan-risk-trainer", 
    optimization_prediction_type="classification",
    optimization_objective="minimize-log-loss", 
    column_specs={"column_1": "auto", "column_2": "numeric"}, # modify to use the proper column names
    labels={'key': 'value'} )

model = job.run(
    dataset=dataset,
    target_column="Default",
    training_fraction_split=0.6,
    validation_fraction_split=0.2,
    test_fraction_split=0.2,
    budget_milli_node_hours=1000, # 1 node hour (it is in milli seconds)
    model_display_name="LoanRisk",
    disable_early_stopping=False,
)
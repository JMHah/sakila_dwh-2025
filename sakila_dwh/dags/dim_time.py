from airflow.sdk import dag, task
from airflow.exceptions import AirflowFailException
import logging, time
from airflow.providers.microsoft.mssql.hooks.mssql import MsSqlHook
from includes.dim_time_lib import generate_dim_time

@dag(
    schedule=None,
    catchup=False,
    tags=['IST346','testing'],
)

def dim_time():

    @task
    def load():
        """
        Load the dim_time table in the data warehouse.
        """
        verificaton_sql = """
        SELECT COUNT(*) from [sakila_dwh].[dim_time]
        """
        logger = logging.getLogger(__name__)

        hook_db = MsSqlHook(mssql_conn_id='cisat_sql')

        conn = hook_db.get_conn()

        times = generate_dim_time()

        cursor = conn.cursor()
        cursor.execute("alter table [sakila_dwh].[fact_rental] drop constraint if exists [fk_fact_rental_rental_time_key]")
        cursor.execute("truncate table [sakila_dwh].[dim_time]")

        start = time.perf_counter()

        conn.bulk_copy("[sakila_dwh].[dim_time]", times['values'])

        end = time.perf_counter()

        insert_duration = end - start
        logger.info(f"Inserted took {insert_duration:0.4f} seconds")

        cursor.execute("""
                    ALTER TABLE [sakila_dwh].[fact_rental]
                    ADD CONSTRAINT [fk_fact_rental_rental_time_key]
                    FOREIGN KEY ([rental_time_key])
                    REFERENCES [sakila_dwh].[dim_time]([time_key])
        """)
        conn.commit()

        cursor.execute(verificaton_sql)
        row = cursor.fetchone()
        if row[0] != len(times['values']):
            msg = f"Expected {len(times['values'])} rows but found {row[0]} rows"
            logger.error(msg)
            raise AirflowFailException(msg)
        success_msg = f"dim_time loaded with {row[0]} rows"
        logger.info(success_msg)
        return success_msg

    load()

dim_time()
    
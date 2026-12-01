import logging

import pytest
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import (
    DateType,
    DoubleType,
    IntegerType,
    StringType,
    StructField,
    StructType,
    TimestampType,
)

from tests.resources.file_df_connection.test_data import data

logger = logging.getLogger(__name__)


@pytest.fixture
def init_df(spark: SparkSession) -> DataFrame:
    df_schema = StructType(
        [
            StructField("ID", IntegerType()),
            StructField("PHONE_NUMBER", StringType()),
            StructField("REGION", StringType()),
            StructField("NUMBER", IntegerType()),
            StructField("BIRTH_DATE", DateType()),
            StructField("REGISTERED_AT", TimestampType()),
            StructField("ACCOUNT_BALANCE", DoubleType()),
        ],
    )
    df = spark.createDataFrame(data, schema=df_schema)
    return df


@pytest.fixture
def init_df_with_mixed_column_naming(init_df: DataFrame) -> DataFrame:
    return init_df.select(
        init_df.ID.alias("Id"),
        init_df.PHONE_NUMBER.alias("Phone Number"),
        init_df.REGION.alias("region"),
        init_df.NUMBER.alias("NUMBER"),
        init_df.BIRTH_DATE.alias("birth_DATE"),
        init_df.REGISTERED_AT.alias("Registered At"),
        init_df.ACCOUNT_BALANCE.alias("account_balance"),
    )

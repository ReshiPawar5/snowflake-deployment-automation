import snowflake.connector
import yaml
import os


def load_config(environment):
    with open("config/config.yaml", "r") as file:
        configs = yaml.safe_load(file)
    return configs[environment]


def connect_snowflake(config):
    conn = snowflake.connector.connect(
        user=config["user"],
        password=config["password"],
        account=config["account"],
        warehouse=config["warehouse"],
        database=config["database"],
        schema=config["schema"],
    )
    return conn


def execute_sql_files(connection):
    cursor = connection.cursor()

    for file in os.listdir("sql"):
        if file.endswith(".sql"):
            file_path = os.path.join("sql", file)

            with open(file_path, "r") as f:
                sql_command = f.read()
                cursor.execute(sql_command)
                print(f"✅ Executed: {file}")

    cursor.close()


if __name__ == "__main__":
    environment = "dev"  # change to prod when needed

    config = load_config(environment)
    connection = connect_snowflake(config)

    try:
        execute_sql_files(connection)
        print("🎉 Deployment completed successfully!")
    except Exception as e:
        print("❌ Error occurred:", e)
    finally:
        connection.close()
        print("🔒 Connection closed.")
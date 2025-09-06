from prefect import task, flow

@task
def create_greeting(name):
    return f"Hello, {name}!"

@flow
def sub_flow():
    res = 3
    return res

@flow
def hello_world():
    task_result = create_greeting("PRIYANK")
    sub_flow_result = sub_flow()

    print(task_result + f"{sub_flow_result}")

if __name__ == "__main__":
    hello_world()
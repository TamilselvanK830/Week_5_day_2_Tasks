
import asyncio
import time
from tqdm.asyncio import tqdm

# Ten sample questions
questions = [
    "What is Python?",
    "What is machine learning?",
    "Explain deep learning.",
    "What is an API?",
    "What is artificial intelligence?",
    "Explain neural networks.",
    "What is NLP?",
    "What is a database?",
    "What is cloud computing?",
    "Explain generative AI."
]


# Simulated asynchronous LLM call
async def ask(q):
    start = time.time()

    try:
        # Simulate one failed request
        if q == "What is an API?":
            await asyncio.sleep(1)
            raise Exception("Simulated API error")

        # Simulate API response time
        await asyncio.sleep(2)

        return {
            "question": q,
            "status": "Success",
            "time": round(time.time() - start, 2)
        }

    except Exception:
        return {
            "question": q,
            "status": "Failed",
            "time": round(time.time() - start, 2)
        }


# Sequential execution
async def run_sequential():
    print("\nRunning sequential calls...")

    start = time.time()
    results = []

    for question in questions:
        result = await ask(question)
        results.append(result)

    total_time = round(time.time() - start, 2)

    return results, total_time



# Parallel execution with semaphore and progress bar
async def run_parallel():
    print("\nRunning parallel calls (limit 3)...")

    semaphore = asyncio.Semaphore(3)

    async def limited_ask(question):
        async with semaphore:
            return await ask(question)

    start = time.time()

    tasks = [
        asyncio.create_task(limited_ask(q))
        for q in questions
    ]

    results = []

    for completed_task in tqdm(
        asyncio.as_completed(tasks),
        total=len(tasks),
        desc="Processing questions"
    ):
        result = await completed_task
        results.append(result)

    total_time = round(time.time() - start, 2)

    return results, total_time


# Print results table
def print_results(results):
    print("\n{:<30} {:<12} {:<10}".format(
        "Question", "Status", "Time(s)"
    ))

    print("-" * 55)

    for result in results:
        if isinstance(result, Exception):
            print("{:<30} {:<12} {:<10}".format(
                "Unknown", "Failed", "-"
            ))
        else:
            print("{:<30} {:<12} {:<10}".format(
                result["question"][:29],
                result["status"],
                result["time"]
            ))


# Main program
async def main():

    sequential_results, sequential_time = await run_sequential()

    parallel_results, parallel_time = await run_parallel()

    print("\n" + "=" * 55)
    print("SEQUENTIAL RESULTS")
    print("=" * 55)

    print_results(sequential_results)

    print("\n" + "=" * 55)
    print("PARALLEL RESULTS")
    print("=" * 55)

    print_results(parallel_results)

    print("\n" + "=" * 55)
    print("TIME COMPARISON")
    print("=" * 55)

    print(f"Sequential: {sequential_time} seconds")
    print(f"Parallel (limit 3): {parallel_time} seconds")


if __name__ == "__main__":
    asyncio.run(main())

# import asyncio
import time

# async def task(name):
#     print(f"Starting task {name}")
#     await asyncio.sleep(1)   # Simulates a non-blocking I/O operation
#     print(f"Finished task {name}")

# async def main():
#     # Schedule 3 tasks to run concurrently
#     await asyncio.gather(
#         task("A"),
#         task("B"),
#         task("C")
#     )

# # Start the event loop
# asyncio.run(main())



# def task(name):
#     print(f"Starting task {name}")
#     time.sleep(1)   # Simulates a non-blocking I/O operation
#     print(f"Finished task {name}")

# def main():
#     # Schedule 3 tasks to run concurrently
#         task("A"),
#         task("B"),
#         task("C")

# # Start the event loop
# main()


import asyncio
import random

# Simulate fetching weather data
async def get_weather(city):
    print(f"Fetching weather for {city}...")
    await asyncio.sleep(random.randint(1, 3))  # Simulates network delay
    print(f"Weather for {city} fetched!")
    return f"{city}: Sunny"

async def main():
    cities = ["New York", "London", "Tokyo"]
    
    # Start all tasks at once
    tasks = [get_weather(city) for city in cities]
    
    # Wait for all tasks to complete
    results = await asyncio.gather(*tasks)
    
    print("All weather data fetched:")
    for res in results:
        print(res)

# Run the async program
asyncio.run(main())


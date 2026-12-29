import asyncio

###### Example 1 ######
async def video_creation():
    print("1. Paste prompt in antigravity and enter")
    await asyncio.sleep(3)
    print("4. Video is ready")

async def web_dev():
    print("2. Open VS code and paste prompt and enter")
    await asyncio.sleep(2)
    print("3. Websiite is ready")

async def work_start():
    print("Open antigravity")
    await asyncio.gather(video_creation(), web_dev())
    print("Work done")

asyncio.run(work_start())



###### Example 2 ######


# 1. Define pause-able functions with 'async def'
async def make_toast():
    print("1. Put bread in toaster...")
    await asyncio.sleep(2)  # 'await' pauses this function for 2 seconds
    print("4. Toast is done!")

async def fry_eggs():
    print("2. Put eggs in pan...")
    await asyncio.sleep(3)  # 'await' pauses this function for 3 seconds
    print("5. Eggs are done!")

# 2. Group them together to run at the same time
async def make_breakfast():
    print("0. Starting breakfast...")
    # asyncio.gather runs both functions together
    await asyncio.gather(make_toast(), fry_eggs())
    print("6. Breakfast is ready!")

# 3. Start the manager to run the main function
asyncio.run(make_breakfast())

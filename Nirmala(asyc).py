import asyncio

async def fn():
	print('This is ')
	await asyncio.sleep(1)
	print('asynchronous programming')
	await asyncio.sleep(1)
	print('and not multithreading')

asyncio.run(fn())

'''
# Async Event Loop in Python:
---------------------------
'''

import asyncio

async def fn():

	print("one")
	await asyncio.sleep(1)
	await fn2()
	print('four')
	await asyncio.sleep(1)
	print('five')
	await asyncio.sleep(1)

async def fn2():
	await asyncio.sleep(1)
	print("two")
	await asyncio.sleep(1)
	print("three")
asyncio.run(fn())
'''
# asyncio.create_task(fn2()):
----------------------------
'''
import asyncio

async def fn():

	task = asyncio.create_task(fn2())
	print("one")
	print("foun")
	await asyncio.sleep(1)
	print('five')
	await asyncio.sleep(1)
async def fn2():
	print("two")
	await asyncio.sleep(1)
	print("three")

asyncio.run(fn())


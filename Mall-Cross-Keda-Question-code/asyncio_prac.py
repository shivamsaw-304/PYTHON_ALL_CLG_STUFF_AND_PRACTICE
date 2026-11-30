# # sync vs async 
# # sytnc - aik block ko complete hone ne baad new sync karta hain
# # async - prev sync ko pause karke new  sync ko execute karna 
# import asyncio


# async def asyncFun1():
#     print("start the asynce function")

#     await asyncio.sleep(10)
   

#     print("program end ")

# async def asyncFun2():
#     print("second async ")
#     for i in range(3):
#         print(i)
#     await asyncio.sleep(3)
#     for i in range(7):
#         print(i)

#     print("second funtion end ")


# async def go():
#    await asyncio.gather(
#         asyncFun1(),
#         asyncFun2()
#     )

# asyncio.run(go())

import asyncio
class FoodOrder:

    def __init__(self,coustomerName,foodName , preparationTime):
        self.foodName = foodName
        self.preparationTime = preparationTime
        self.coustomerName  = coustomerName

    async def prepareOrder(self):
        print(f"customer name  : {self.coustomerName}")

        print("ORDER STARTED")
        await asyncio.sleep(self.preparationTime)

        print(f"order completed for {self.coustomerName}")



order1= FoodOrder("amit", "pizza", 3)
order2 = FoodOrder("Rahul" ,"burger",5)


async def main():
    await asyncio.gather(order1.prepareOrder(),order2.prepareOrder())

asyncio.run(main())


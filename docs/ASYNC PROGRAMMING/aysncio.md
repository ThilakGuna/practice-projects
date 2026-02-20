To call a asyncio to pass a task to new thread:
      -> asyncio.to_thread(func, *args, **kwargs)
      -> func must be a function without calling it yet. (Means that a query should be executed directly here, if ot is executed it will run in main thread)
      -> args and kwargs are optional 

      Example:
      def sync_query():
            return db.query(User).where(User.id == 1).first()

            user = await asyncio.to_thread(sync_query)


To call a asyncio with running query directly, wrap it inside a function:
      -> Use lambda function.

      Example:
      async def get_user(): 
            user = await asyncio.to_thread(lambda: db.query(User).where(User.id == 1).first()) 
            return user


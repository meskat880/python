from pydantic import BaseModel, ValidationError
import asyncio, time, httpx


class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str

# Upgrade fetch_post to Async
async def fetch_post(client,post_id: int) -> Post | None:
    try:
        url=f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response=await client.get(url, timeout=5.0)
        response.raise_for_status()
        return Post.model_validate(response.json())
    except httpx.HTTPError as err:
        print(err)
        return None
    except ValidationError as err:
        print(err)
        return None
# Time 5 Posts One-by-One vs. All at Once
async def main() -> None:
    post_ids = [1, 2, 3, 4, 5]

    async with httpx.AsyncClient() as client:
        # 1. Sequential (one by one)
        start = time.perf_counter()
        for post_id in post_ids:
            await fetch_post(client, post_id)
        print(f"Sequential: {time.perf_counter() - start:.2f}s")

        # 2. Concurrent (all 5 at once)
        start = time.perf_counter()
        tasks = [fetch_post(client, pid) for pid in post_ids]
        posts = await asyncio.gather(*tasks)
        print(f"Concurrent: {time.perf_counter() - start:.2f}s")

        # 3. Print the validated results
        for post in posts:
            if post is not None:
                print(f"Post {post.id}: {post.title}")


asyncio.run(main())
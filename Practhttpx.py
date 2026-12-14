from pydantic import BaseModel, ValidationError
import httpx

class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str

def fetch_post(post_id: int) -> Post | None:
    try:
        url=f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response=httpx.get(url, timeout=5.0)
        response.raise_for_status()
        return Post.model_validate(response.json())
    except httpx.HTTPError as err:
        print(err)
        return None
    except ValidationError as err:
        print(err)
        return None

post = fetch_post(1)
# type narrowing
# if post is not None:
#     print(post.model_dump())
#     print(post.model_dump_json(indent=2))
# results in httperror
# print(fetch_post(999999)) 
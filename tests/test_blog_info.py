import unittest

from altamino.api._async.sub.blogs import CommunityBlogsModule


class FakeResponse:
    def __init__(self, value):
        self.value = value

    async def json(self):
        return self.value


class FakeRequester:
    def __init__(self, response):
        self.response = response
        self.calls = []

    async def make_async_request(self, method, path, data=None):
        self.calls.append((method, path, data))
        return FakeResponse(self.response)


class TestGetBlogInfo(unittest.IsolatedAsyncioTestCase):
    async def test_returns_blog_object_by_id(self):
        client = object.__new__(CommunityBlogsModule)
        client.comId = 123
        client.req = FakeRequester({"blog": {"blogId": "blog-1", "content": "Presentación"}})

        blog = await client.get_blog_info("blog-1")

        self.assertEqual(client.req.calls, [("GET", "/x123/s/blog/blog-1", None)])
        self.assertEqual(blog.blogId, "blog-1")
        self.assertEqual(blog.content, "Presentación")


if __name__ == "__main__":
    unittest.main()

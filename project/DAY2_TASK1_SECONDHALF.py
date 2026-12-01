import requests

url = "https://jsonplaceholder.typicode.com"

def explain_status(code):
    if code == 200:
        return "OK"
    elif code == 201:
        return "Created"
    elif code == 400:
        return "Bad request"
    elif code == 401:
        return "Unauthorized"
    elif code == 404:
        return "Not found"
    elif code == 500:
        return "Server error"
    else:
        return "Unknown status"

res = requests.get(url + "/users", timeout = 10)
users = res.json()

for user in users[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")

data = {"title" : "My first post", "body" : "Hello world", "userId" : 1}
res = requests.post(url + "/posts", json = data, timeout = 10)
print(f"POST : {res.status_code}, id : {res.json()['id']}")

put_res = requests.put(url + "/posts/1", json = {"id" : 1, "title" : "Updated title", "body" : "Updated body", "userId" : 1}, timeout = 10)
patch_res = requests.patch(url + "/posts/1", json = {"title" : "Patched title"}, timeout = 10)
del_res = requests.delete(url + "/posts/1", timeout = 10)

print(f"PUT : {put_res.status_code} | PATCH : {patch_res.status_code} | DELETE : {del_res.status_code}")

res = requests.get(url + "/posts/9999", timeout = 10)
print(f"GET /posts/9999 -> {res.status_code} {explain_status(res.status_code)}")
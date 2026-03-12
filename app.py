from datetime import datetime

from aiohttp import web


ads = {}
next_id = 1

routes = web.RouteTableDef()


@routes.post("/ads")
async def create_ad(request):
    global next_id

    data = await request.json()

    title = data.get("title")
    description = data.get("description")
    owner = data.get("owner")

    if not title or not description or not owner:
        return web.json_response({"error": "Не заполнены все поля"}, status=400)

    ad = {
        "id": next_id,
        "title": title,
        "description": description,
        "owner": owner,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    ads[next_id] = ad
    next_id += 1

    return web.json_response(ad, status=201)


@routes.get("/ads/{ad_id}")
async def get_ad(request):
    ad_id = int(request.match_info["ad_id"])
    ad = ads.get(ad_id)
    if not ad:
        return web.json_response({"error": "Объявление не найдено"}, status=404)
    return web.json_response(ad)


@routes.put("/ads/{ad_id}")
async def update_ad(request):
    ad_id = int(request.match_info["ad_id"])
    ad = ads.get(ad_id)
    if not ad:
        return web.json_response({"error": "Объявление не найдено"}, status=404)

    data = await request.json()

    title = data.get("title")
    description = data.get("description")
    owner = data.get("owner")

    if title:
        ad["title"] = title
    if description:
        ad["description"] = description
    if owner:
        ad["owner"] = owner

    ads[ad_id] = ad

    return web.json_response(ad)


@routes.delete("/ads/{ad_id}")
async def delete_ad(request):
    ad_id = int(request.match_info["ad_id"])
    ad = ads.get(ad_id)
    if not ad:
        return web.json_response({"error": "Объявление не найдено"}, status=404)

    del ads[ad_id]
    return web.json_response({"message": "Объявление удалено"})


def main():
    app = web.Application()
    app.add_routes(routes)
    web.run_app(app, host="127.0.0.1", port=8080)


if __name__ == "__main__":
    main()



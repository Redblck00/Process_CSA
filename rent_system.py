
ROUTE_RENTS = {
    ("Ulaanbaatar", "Zavkhan"): [
        "Kharkhorin Guest House",
        "Tsetserleg Hotel",
        "Tariat Tourist Ger Camp",
        "Uliastai Hotel"
    ],
    ("Ulaanbaatar", "Darkhan"): [
        "Orkhon Hotel",
        "Darkhan Travel Lodge"
    ]
}

def find_rent_places(origin, destination):
    # Алдааны шалгалт
    if not isinstance(origin, str) or not isinstance(destination, str):
        raise ValueError("Хотын нэр буруу байна")

    route_key = (origin, destination)

    if route_key not in ROUTE_RENTS:
        raise ValueError("Энэ чиглэлд мэдээлэл байхгүй")

    return ROUTE_RENTS[route_key]
def get_available_routes():
    """
    Системд бүртгэлтэй бүх маршрутын жагсаалтыг буцаах.
    Returns:
        list[tuple]: (origin, destination) хосын жагсаалт
    """
    return list(ROUTE_RENTS.keys())

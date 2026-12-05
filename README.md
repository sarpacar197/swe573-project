# Craft Heritage Archive

A community archive of local and traditional handicrafts (hand-woven carpets, kilims, pottery and more). Users add crafts they know, others add how they are made, and everyone can follow contributors and search by craft type and region.

## Requirements

- Git
- Docker, or Python 3.12 or newer if you run it without Docker

```
git clone https://github.com/sarpacar197/swe573-project.git
cd swe573-project
```

## Run with Docker

```
docker build -t craft-archive .
docker run --name craft-archive -p 8000:8000 -e DEBUG=1 craft-archive
```

Open http://localhost:8000. The container uses SQLite, so the data is gone when the container is removed.

To create an admin user for http://localhost:8000/admin/, in a second terminal:

```
docker exec -it craft-archive python manage.py createsuperuser
```

## Run without Docker

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

On Linux and macOS the second line is `source .venv/bin/activate`.

## Demo data

Set `DEMO_PASSWORD` to a password of your choice and run:

```
python manage.py seed_demo
```

It adds the users `demo_ayse`, `demo_mehmet` and `demo_test` with nine crafts (eight of them with a place on the map), stories and follows. Running it again updates the texts and does not add anything twice. The photos in `demo_photos/` are from Wikimedia Commons, their authors and licences are in `seed_demo.py`.

## Third-party software and data

- [Leaflet](https://leafletjs.com) 1.9.4 draws the maps, loaded from unpkg. BSD-2-Clause licence.
- Map tiles from [OpenStreetMap](https://www.openstreetmap.org/copyright). The data is under the ODbL licence and the attribution is shown on every map.
- The Python packages are listed in `requirements.txt`.

## Run the tests

```
python manage.py test -v 2
```

## Environment variables

All of them are optional when running locally.

| Name | Meaning | Default |
|---|---|---|
| `SECRET_KEY` | Django secret key, must be set in production | a key for local use only |
| `DEBUG` | `1` is on, anything else is off. Use `0` in production | `1` |
| `ALLOWED_HOSTS` | Host names, separated by commas | `localhost,127.0.0.1` |
| `PORT` | Port inside the container | `8000` |
| `DATABASE_URL` | Database address, for example `postgres://user:password@host/name` | SQLite file |
| `CLOUDINARY_URL` | Cloudinary address for the photos, for example `cloudinary://key:secret@cloud` | photos are saved in `media/` |

The API documentation (Swagger UI) is at `/api/docs/`.

## Deploy to Render

1. Create a Cloudinary account and copy the `CLOUDINARY_URL` value from its dashboard.
2. In Render choose New > Blueprint and select this repository. Render reads `render.yaml`.
3. Enter `CLOUDINARY_URL` when Render asks for it and start the deploy.
4. To create an admin user, set `DATABASE_URL` on your own computer to the external address of the Render database and run `python manage.py createsuperuser`.

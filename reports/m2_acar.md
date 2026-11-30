# Milestone 2 report: Craft Heritage Archive

Sarp Acar, SWE 573

| | |
|---|---|
| Repository | https://github.com/sarpacar197/swe573-project |
| Site | https://craft-archive.onrender.com |
| API docs | https://craft-archive.onrender.com/api/docs/ |
| Pre-release | TODO: link of 0.2.0-beta (tag milestone-2) |
| Video | https://www.youtube.com/watch?v=Hc5wfywe7sU |
| Test account | `demo_test`, password is on Moodle |

Documents: [SRS](https://github.com/sarpacar197/swe573-project/blob/main/docs/SRS.md), [design](https://github.com/sarpacar197/swe573-project/blob/main/docs/design.md), [elicitation](https://github.com/sarpacar197/swe573-project/blob/main/docs/elicitation.md), [install steps](https://github.com/sarpacar197/swe573-project/blob/main/README.md), [AI usage](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md)

## Status

You can sign up, add a craft with a photo, write how a craft is made, follow people, see your feed and filter crafts. There is also an API with Swagger. It runs on Render with PostgreSQL, photos are on Cloudinary.

Editing and deleting, keyword search, follower lists, password change and reporting are left for the final.

Known problems:
- "istanbul" does not find "İstanbul"
- the free Render server sleeps, the first page can be slow
- the free database expires after some time
- no CI yet, I run the tests by hand

Milestone 1: I only gave general information about the progress, there was no specific presentation and there is no SRS from then. The first SRS version is 0.1 from 27.11.

## Requirements

Completed means documented, tested and deployed. 20 completed, 12 partial, 8 not started.

| ID | Requirement | Status | Code | Test | Live |
|---|---|---|---|---|---|
| FR-01 | Register | completed | [forms.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/forms.py), [serializers.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/serializers.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/accounts/signup/](https://craft-archive.onrender.com/accounts/signup/) |
| FR-02 | Log in / log out | completed | [urls.py](https://github.com/sarpacar197/swe573-project/blob/main/config/urls.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/accounts/login/](https://craft-archive.onrender.com/accounts/login/) |
| FR-04 | API token | completed | [urls.py](https://github.com/sarpacar197/swe573-project/blob/main/config/urls.py) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| FR-05 | Public profile | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| FR-07 | Add a craft | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-08 | Craft list | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-09 | Craft detail | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-11 | Predefined craft types | partial, no test for a wrong type | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) |  | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-12 | Images only, max 5 MB | completed | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-13 | Add a making story | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [StoryPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-15 | Stories oldest first | completed | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) | [CraftAndStoryTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-16 | Follow / unfollow | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [FollowModelTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| FR-18 | Feed | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [FeedTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/feed/](https://craft-archive.onrender.com/feed/) |
| FR-19 | Empty feed message | completed | [feed.html](https://github.com/sarpacar197/swe573-project/blob/main/archive/templates/archive/feed.html) | [FeedTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/feed/](https://craft-archive.onrender.com/feed/) |
| FR-20 | Filter by type | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/?craft_type=kilim](https://craft-archive.onrender.com/?craft_type=kilim) |
| FR-21 | Filter by region | partial, İ problem in search | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-23 | Combine filters | partial, no keyword yet | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-24 | Moderation in the admin | partial, not fully tested, no search by contributor | [admin.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/admin.py) | [AdminTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/admin/](https://craft-archive.onrender.com/admin/) |
| FR-26 | REST API with Swagger | partial, MVP endpoints only | [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| FR-27 | No sale features | partial, checked by hand | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) |  | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| NFR-01 | Usability | partial, tried only by me |  |  | [/](https://craft-archive.onrender.com/) |
| NFR-02 | Accessibility | completed, no screen reader test | [base.html](https://github.com/sarpacar197/swe573-project/blob/main/archive/templates/base.html) | [AccessibilityTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-03 | Security | completed | [settings.py](https://github.com/sarpacar197/swe573-project/blob/main/config/settings.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-04 | Performance | partial, measured by hand (under 0.05 s locally, 1,000 crafts) | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) |  | [/](https://craft-archive.onrender.com/) |
| NFR-05 | Docker | partial, tried by hand | [Dockerfile](https://github.com/sarpacar197/swe573-project/blob/main/Dockerfile) |  |  |
| NFR-06 | Render and PostgreSQL | partial, checked by hand | [render.yaml](https://github.com/sarpacar197/swe573-project/blob/main/render.yaml) |  | [/](https://craft-archive.onrender.com/) |
| NFR-07 | Little custom code | completed | [archive/](https://github.com/sarpacar197/swe573-project/tree/main/archive) |  |  |
| NFR-08 | Automated tests | completed | [tests.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [test_results.txt](https://github.com/sarpacar197/swe573-project/blob/main/reports/test_results.txt) |  |
| NFR-09 | Privacy | completed | [serializers.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/serializers.py) | [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| NFR-10 | Documentation | completed | [README](https://github.com/sarpacar197/swe573-project/blob/main/README.md) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| NFR-12 | Turkish characters | partial, İ problem in search | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-13 | Up during the demo | partial, demo is on 01.12 |  |  | [/](https://craft-archive.onrender.com/) |

Not started: FR-03 Change password, FR-06 Edit own profile, FR-10 Edit / delete own craft, FR-14 One story per user, edit / delete, FR-17 Followers / following lists, FR-22 Keyword search, FR-25 Report content, NFR-11 Content rights checkbox. There was not enough time, so I did the main flow first.

## Design changes

- Photos moved to Cloudinary, Render deletes local files on every deploy
- The photo size check is in the model, so the form and the API share it
- `craft_detail` is one function because the page also takes the story form
- The page and the API use the same `filter_crafts` function

## API examples

From a local server with the demo data.

**List crafts with filters**

```
curl "http://localhost:8000/api/crafts/?craft_type=pottery&region=avanos"
```

```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 9,
      "title": "Avanos pottery",
      "description": "Plates and vases in a pottery workshop in Avanos, Cappadocia.\n\nPhoto: Alexey Komarov, CC BY-SA 4.0, Wikimedia Commons",
      "craft_type": "pottery",
      "region": "Avanos, Nevşehir",
      "photo": "http://localhost:8000/media/crafts/avanos.jpg",
      "contributor": "demo_mehmet",
      "created_at": "2026-11-28T21:00:08.317532Z"
    }
  ]
}
```

**Add a making story**

```
curl -X POST http://localhost:8000/api/crafts/5/stories/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"body": "The warp threads are stretched on the loom first."}'
```

```
HTTP/1.1 201 Created
{"id":7,"body":"The warp threads are stretched on the loom first.","author":"demo_test","created_at":"2026-11-30T09:02:00.350694Z"}
```

**Follow a user and look at the profile**

```
curl -X POST http://localhost:8000/api/users/demo_ayse/follow/ \
  -H "Authorization: Token <token>"
curl http://localhost:8000/api/users/demo_ayse/
```

```
HTTP/1.1 201 Created

{"username":"demo_ayse","bio":"I collect stories about carpets and kilims.","region":"Uşak","followers_count":1,"following_count":1}
```

## Tests

58 tests, all pass: [output](https://github.com/sarpacar197/swe573-project/blob/main/reports/test_results.txt). Run with `python manage.py test -v 2`.

- Automated: models, pages, forms, photo rules, follow, feed, filters, API, accessibility
- By hand: the live site, photo upload, data after a redeploy, tests on PostgreSQL in Docker (57 tests then)
- User test: I only tried it myself, nobody else has tested it yet
- Not tested: deleting in the admin, a wrong craft type, a screen reader, many users at once

## Next

Edit and delete (#19, #20), search (#21), profile (#22), follower lists (#23), password (#24), CI (#25), final report (#27). The reflection comes with the Milestone Review on 05.12.

## AI usage

Most of the implementation was done by AI (Claude Code), also the tests, the docs, the issue and PR texts and the draft of this report. I chose the architecture and the tech stack, read the code and tried the site. The bigger tasks are in [AI_USAGE.md](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md).

## Individual contributions

**Member:** Sarp Acar, individual project

**Main contributions:** I chose the architecture and the tech stack, read the code, set up Render and Cloudinary, loaded the demo data, merged the pull requests and recorded the video.

**API:** `POST /api/crafts/{id}/stories/` adds a making story. The author comes from the token, the craft from the address. Example above.

**Issues:** #4 to #17 are code, [#3](https://github.com/sarpacar197/swe573-project/issues/3) and [#18](https://github.com/sarpacar197/swe573-project/issues/18) are documents.

**Pull requests:** no conflicts. They were merged without a review on GitHub. The commits are from 27 to 30 November.

| PR | Issue | Content |
|---|---|---|
| [#28](https://github.com/sarpacar197/swe573-project/pull/28) | [#3](https://github.com/sarpacar197/swe573-project/issues/3) | SRS, elicitation, design |
| [#29](https://github.com/sarpacar197/swe573-project/pull/29) | [#4](https://github.com/sarpacar197/swe573-project/issues/4) | Django project, custom User |
| [#30](https://github.com/sarpacar197/swe573-project/pull/30) | [#5](https://github.com/sarpacar197/swe573-project/issues/5) | Models and admin |
| [#31](https://github.com/sarpacar197/swe573-project/pull/31) | [#6](https://github.com/sarpacar197/swe573-project/issues/6) | Sign up, login, logout |
| [#32](https://github.com/sarpacar197/swe573-project/pull/32) | [#7](https://github.com/sarpacar197/swe573-project/issues/7) | Craft list, detail, add form |
| [#33](https://github.com/sarpacar197/swe573-project/pull/33) | [#8](https://github.com/sarpacar197/swe573-project/issues/8) | Making stories |
| [#34](https://github.com/sarpacar197/swe573-project/pull/34) | [#9](https://github.com/sarpacar197/swe573-project/issues/9) | Profiles and follow |
| [#35](https://github.com/sarpacar197/swe573-project/pull/35) | [#10](https://github.com/sarpacar197/swe573-project/issues/10) | Feed |
| [#36](https://github.com/sarpacar197/swe573-project/pull/36) | [#11](https://github.com/sarpacar197/swe573-project/issues/11) | Filters |
| [#37](https://github.com/sarpacar197/swe573-project/pull/37) | [#12](https://github.com/sarpacar197/swe573-project/issues/12) | API part 1 |
| [#38](https://github.com/sarpacar197/swe573-project/pull/38) | [#13](https://github.com/sarpacar197/swe573-project/issues/13) | API part 2 and Swagger |
| [#39](https://github.com/sarpacar197/swe573-project/pull/39) | [#14](https://github.com/sarpacar197/swe573-project/issues/14) | Accessibility |
| [#40](https://github.com/sarpacar197/swe573-project/pull/40) | [#15](https://github.com/sarpacar197/swe573-project/issues/15) | Docker and README |
| [#41](https://github.com/sarpacar197/swe573-project/pull/41) | [#16](https://github.com/sarpacar197/swe573-project/issues/16) | Render, PostgreSQL, Cloudinary |
| [#42](https://github.com/sarpacar197/swe573-project/pull/42) | [#17](https://github.com/sarpacar197/swe573-project/issues/17) | Demo data |
| [#43](https://github.com/sarpacar197/swe573-project/pull/43) | [#18](https://github.com/sarpacar197/swe573-project/issues/18) | Document updates |

## References

Demo photos from Wikimedia Commons:
- [Wool Carpet (Medallion Kind)](https://commons.wikimedia.org/wiki/File:Wool_Carpet_(Medallion_Kind).jpg), public domain
- [Eastern Anatolian kilim, Yaşar Museum](https://commons.wikimedia.org/wiki/File:Eastern_Anatolian_kilim,_20th_century,_Ya%C5%9Far_Museum.jpg), Koray, CC BY-SA 4.0
- [Kütahya City Museum 9118](https://commons.wikimedia.org/wiki/File:K%C3%BCtahya_City_Museum_9118.jpg), Dosseman, CC BY-SA 4.0
- [Iznik Tile, 1560](https://commons.wikimedia.org/wiki/File:Unknown,_Turkey,_1560_-_Iznik_Tile_-_Google_Art_Project.jpg), public domain
- [Pottery workshop in Avanos](https://commons.wikimedia.org/wiki/File:In_a_pottery_workshop_in_Avanos,_Cappadocia,_Turkey,_May,_2015-1.jpg), Alexey Komarov, CC BY-SA 4.0

Libraries: [requirements.txt](https://github.com/sarpacar197/swe573-project/blob/main/requirements.txt)

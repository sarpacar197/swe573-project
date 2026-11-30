# Milestone 2: Craft Heritage Archive

Sarp Acar, SWE 573

- Repo: https://github.com/sarpacar197/swe573-project
- Site: https://craft-archive.onrender.com
- API docs: https://craft-archive.onrender.com/api/docs/
- Pre-release: https://github.com/sarpacar197/swe573-project/releases/tag/milestone-2 (0.2.0-beta)
- Video: https://www.youtube.com/watch?v=Hc5wfywe7sU
- Test account: `demo_test`, password is on Moodle
- Docs: [SRS](https://github.com/sarpacar197/swe573-project/blob/main/docs/SRS.md), [design](https://github.com/sarpacar197/swe573-project/blob/main/docs/design.md), [elicitation](https://github.com/sarpacar197/swe573-project/blob/main/docs/elicitation.md), [install](https://github.com/sarpacar197/swe573-project/blob/main/README.md), [AI usage](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md)

## Where it is now

The main flow works: sign up, add a craft with a photo, write how it's made, follow people, see the feed, filter. There is an API too.

Not working well yet: "istanbul" doesn't find "İstanbul", the free server is slow on the first visit, the free database expires after some time, no CI.

At Milestone 1 I only talked about the general progress. There was no SRS yet, so the changelog starts from version 0.1 (27.11).

## Requirements

20 completed (documented, tested, deployed), 12 partial, 8 not started.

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

Not started: FR-03 Change password, FR-06 Edit own profile, FR-10 Edit / delete own craft, FR-14 One story per user, edit / delete, FR-17 Followers / following lists, FR-22 Keyword search, FR-25 Report content, NFR-11 Content rights checkbox. I didn't have time, they are for the final.

## Design changes

Photos went to Cloudinary because Render deletes files on every deploy. The photo size check moved to the model, and the page and the API share one filter function.

## API examples

Local server, demo data.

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
      "description": "...",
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

58 tests, all pass ([output](https://github.com/sarpacar197/swe573-project/blob/main/reports/test_results.txt)), run with `python manage.py test -v 2`. I also tried the live site by hand, and the tests on PostgreSQL in Docker. I'm the only one who tested it as a user. Not tested: deleting in the admin, a wrong craft type, screen readers, many users.

## AI usage

Claude Code did most of the implementation, and also the tests, docs, issue and PR texts and the draft of this report. I chose the architecture and the tech stack, read the code and tried the site. See [AI_USAGE.md](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md).

## My part

**Sarp Acar**, individual project. I picked the architecture and the stack, read the code, set up Render and Cloudinary, loaded the demo data, merged the PRs and made the video.

API: `POST /api/crafts/{id}/stories/` adds a making story, the author comes from the token.

Issues: #4 to #17 code, [#3](https://github.com/sarpacar197/swe573-project/issues/3) and [#18](https://github.com/sarpacar197/swe573-project/issues/18) docs. PRs: [#28](https://github.com/sarpacar197/swe573-project/pull/28), [#29](https://github.com/sarpacar197/swe573-project/pull/29), [#30](https://github.com/sarpacar197/swe573-project/pull/30), [#31](https://github.com/sarpacar197/swe573-project/pull/31), [#32](https://github.com/sarpacar197/swe573-project/pull/32), [#33](https://github.com/sarpacar197/swe573-project/pull/33), [#34](https://github.com/sarpacar197/swe573-project/pull/34), [#35](https://github.com/sarpacar197/swe573-project/pull/35), [#36](https://github.com/sarpacar197/swe573-project/pull/36), [#37](https://github.com/sarpacar197/swe573-project/pull/37), [#38](https://github.com/sarpacar197/swe573-project/pull/38), [#39](https://github.com/sarpacar197/swe573-project/pull/39), [#40](https://github.com/sarpacar197/swe573-project/pull/40), [#41](https://github.com/sarpacar197/swe573-project/pull/41), [#42](https://github.com/sarpacar197/swe573-project/pull/42), [#43](https://github.com/sarpacar197/swe573-project/pull/43). No conflicts, no reviews on GitHub. Commits are from 27 to 30 November.

## Next

Edit/delete, search, profile editing, follower lists, password change, CI (issues #19 to #25). Reflection comes with the Milestone Review.

## References

- [Wool Carpet (Medallion Kind)](https://commons.wikimedia.org/wiki/File:Wool_Carpet_(Medallion_Kind).jpg), public domain
- [Eastern Anatolian kilim, Yaşar Museum](https://commons.wikimedia.org/wiki/File:Eastern_Anatolian_kilim,_20th_century,_Ya%C5%9Far_Museum.jpg), Koray, CC BY-SA 4.0
- [Kütahya City Museum 9118](https://commons.wikimedia.org/wiki/File:K%C3%BCtahya_City_Museum_9118.jpg), Dosseman, CC BY-SA 4.0
- [Iznik Tile, 1560](https://commons.wikimedia.org/wiki/File:Unknown,_Turkey,_1560_-_Iznik_Tile_-_Google_Art_Project.jpg), public domain
- [Pottery workshop in Avanos](https://commons.wikimedia.org/wiki/File:In_a_pottery_workshop_in_Avanos,_Cappadocia,_Turkey,_May,_2015-1.jpg), Alexey Komarov, CC BY-SA 4.0
- Libraries: [requirements.txt](https://github.com/sarpacar197/swe573-project/blob/main/requirements.txt)

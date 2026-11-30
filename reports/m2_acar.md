# Milestone 2 report: Craft Heritage Archive

Sarp Acar, SWE 573, 30.11.2026

| | |
|---|---|
| Repository | https://github.com/sarpacar197/swe573-project |
| Deployment | https://craft-archive.onrender.com |
| API documentation | https://craft-archive.onrender.com/api/docs/ |
| Pre-release | TODO: link of 0.2.0-beta (tag milestone-2) |
| Demo video | https://www.youtube.com/watch?v=Hc5wfywe7sU |
| Test account | user `demo_test`, the password is in the Moodle submission |

## 1. Project status

**Works:** sign up, login, adding a craft with a photo, making stories, profiles, following, the feed, filters by type and region, moderation in the Django admin, the REST API with Swagger UI. The site runs on Render with PostgreSQL, the photos are on Cloudinary.

**Does not work yet:** editing and deleting own content, keyword search, follower lists, changing the password, reporting content.

**Known limitations:**
- Searching "istanbul" does not find "İstanbul", because PostgreSQL makes I from i, not İ.
- The free Render service sleeps when nobody visits, so the first page can be slow.
- The free Render database expires after a limited time.
- The tests run only by hand, there is no CI yet (issue [#25](https://github.com/sarpacar197/swe573-project/issues/25)).

**Changes since Milestone 1:** there is no Milestone 1 document in the repository. The first version of the SRS is 0.1 from 27.11.2026. At Milestone 1 only general information about the progress was given, there was no specific presentation.

## 2. Documents

- [SRS with changelog](https://github.com/sarpacar197/swe573-project/blob/main/docs/SRS.md)
- [Design: data model, class diagram, sequence diagram, use cases, API table](https://github.com/sarpacar197/swe573-project/blob/main/docs/design.md)
- [Elicitation](https://github.com/sarpacar197/swe573-project/blob/main/docs/elicitation.md)
- [Installation instructions, Docker, environment variables](https://github.com/sarpacar197/swe573-project/blob/main/README.md)
- [AI usage](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md)

## 3. Requirement status

Completed means documented, tested and deployed. 20 completed, 12 partial, 8 not started, out of 40.

| ID | Requirement | Status | Code | Test | Live |
|---|---|---|---|---|---|
| FR-01 | Register | completed | [forms.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/forms.py), [serializers.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/serializers.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/accounts/signup/](https://craft-archive.onrender.com/accounts/signup/) |
| FR-02 | Log in / log out | completed | [urls.py](https://github.com/sarpacar197/swe573-project/blob/main/config/urls.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/accounts/login/](https://craft-archive.onrender.com/accounts/login/) |
| FR-03 | Change password | not started |  |  |  |
| FR-04 | API token | completed | [urls.py](https://github.com/sarpacar197/swe573-project/blob/main/config/urls.py) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| FR-05 | Public profile | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| FR-06 | Edit own profile | not started |  |  |  |
| FR-07 | Add a craft | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-08 | Craft list | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-09 | Craft detail | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-10 | Edit / delete own craft | not started |  |  |  |
| FR-11 | Predefined craft types | partial: works, no automated test for a wrong type | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) |  | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-12 | Images only, max 5 MB | completed | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) | [CraftPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/new/](https://craft-archive.onrender.com/crafts/new/) |
| FR-13 | Add a making story | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [StoryPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-14 | One story per user, edit / delete | not started |  |  |  |
| FR-15 | Stories oldest first | completed | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) | [CraftAndStoryTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/crafts/2/](https://craft-archive.onrender.com/crafts/2/) |
| FR-16 | Follow / unfollow | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [FollowModelTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| FR-17 | Followers / following lists | not started |  |  |  |
| FR-18 | Feed | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py), [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [FeedTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/feed/](https://craft-archive.onrender.com/feed/) |
| FR-19 | Empty feed message | completed | [feed.html](https://github.com/sarpacar197/swe573-project/blob/main/archive/templates/archive/feed.html) | [FeedTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/feed/](https://craft-archive.onrender.com/feed/) |
| FR-20 | Filter by type | completed | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/?craft_type=kilim](https://craft-archive.onrender.com/?craft_type=kilim) |
| FR-21 | Filter by region | partial: "istanbul" does not find "İstanbul" | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-22 | Keyword search | not started |  |  |  |
| FR-23 | Combine filters | partial: type and region, no keyword yet | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| FR-24 | Moderation in the admin | partial: only opening the admin pages is tested, search by contributor is missing | [admin.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/admin.py) | [AdminTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/admin/](https://craft-archive.onrender.com/admin/) |
| FR-25 | Report content | not started |  |  |  |
| FR-26 | REST API with Swagger | partial: the MVP features are there, the features that are not started have no endpoints | [api.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/api.py) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| FR-27 | No sale features | partial: checked by hand, no automated test | [models.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/models.py) |  | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| NFR-01 | Usability | partial: tried only by the developer, no test with another person |  |  | [/](https://craft-archive.onrender.com/) |
| NFR-02 | Accessibility | completed, not tried with a screen reader | [base.html](https://github.com/sarpacar197/swe573-project/blob/main/archive/templates/base.html) | [AccessibilityTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-03 | Security | completed for the MVP features | [settings.py](https://github.com/sarpacar197/swe573-project/blob/main/config/settings.py) | [AuthPageTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-04 | Performance | partial: measured by hand, under 0.05 s locally with 1,000 crafts, no automated test | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) |  | [/](https://craft-archive.onrender.com/) |
| NFR-05 | Docker | partial: works, tried by hand | [Dockerfile](https://github.com/sarpacar197/swe573-project/blob/main/Dockerfile) |  |  |
| NFR-06 | Render and PostgreSQL | partial: works, checked by hand | [render.yaml](https://github.com/sarpacar197/swe573-project/blob/main/render.yaml) |  | [/](https://craft-archive.onrender.com/) |
| NFR-07 | Little custom code | completed | [archive/](https://github.com/sarpacar197/swe573-project/tree/main/archive) |  |  |
| NFR-08 | Automated tests | completed | [tests.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [test_results.txt](https://github.com/sarpacar197/swe573-project/blob/main/reports/test_results.txt) |  |
| NFR-09 | Privacy | completed | [serializers.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/serializers.py) | [ProfileAndFollowTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py), [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/users/demo_ayse/](https://craft-archive.onrender.com/users/demo_ayse/) |
| NFR-10 | Documentation | completed | [README](https://github.com/sarpacar197/swe573-project/blob/main/README.md) | [ApiTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/api/docs/](https://craft-archive.onrender.com/api/docs/) |
| NFR-11 | Content rights checkbox | not started |  |  |  |
| NFR-12 | Turkish characters | partial: stored and shown correctly, search has the İ problem | [views.py](https://github.com/sarpacar197/swe573-project/blob/main/archive/views.py) | [FilterTests](https://github.com/sarpacar197/swe573-project/blob/main/archive/tests.py) | [/](https://craft-archive.onrender.com/) |
| NFR-13 | Up during the demo | partial: the site is up, the demo is on 01.12 |  |  | [/](https://craft-archive.onrender.com/) |

**Deferred, with reason:** the requirements that are not started are planned for the Final release (issues [#19 to #26](https://github.com/sarpacar197/swe573-project/issues)). The time until the MVP was short, so the core workflow came first.

## 4. Design changes

| Change | Reason |
|---|---|
| Photos on Cloudinary | Render deletes local files on every deploy |
| Photo size check moved to the model | The web form and the API use the same rule |
| `craft_detail` is one function | The page shows the craft and also takes the story form |
| `filter_crafts` is shared | The web page and the API filter in the same way |
| `search` parameter left out of the API | Keyword search is planned for Final |

## 5. API examples

Recorded on a local server with the demo data. All endpoints are in [Swagger UI](https://craft-archive.onrender.com/api/docs/).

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

## 6. Test plan and results

| Level | What | How |
|---|---|---|
| Models | ordering, cascade delete, follow constraints | `python manage.py test` |
| Pages | sign up, login, crafts, photo rules, stories, profiles, follow, feed, filters, accessibility | `python manage.py test` |
| API | register, token, crafts, stories, profile, follow, feed, filters, 401 without token, Swagger | `python manage.py test` |
| Deployment | pages over HTTPS, DEBUG off, photo on Cloudinary, data after a redeploy | by hand |
| PostgreSQL | all 57 tests at that time, on PostgreSQL 17 in Docker | by hand |
| User test | core workflow on the live site | tried by me only |

58 tests, all pass. [Verbose output](https://github.com/sarpacar197/swe573-project/blob/main/reports/test_results.txt).

**Not tested:** deleting content in the admin, a wrong craft type, a real screen reader, many users at the same time. Test coverage was not measured.

**User test:** I tried the site myself. A test with another person has not been done yet, so NFR-01 is partial.

## 7. Deployment

https://craft-archive.onrender.com, built from the [Dockerfile](https://github.com/sarpacar197/swe573-project/blob/main/Dockerfile) with [render.yaml](https://github.com/sarpacar197/swe573-project/blob/main/render.yaml). Known issues are in section 1.

## 8. Plan until the final milestone

Edit and delete own content (#19, #20), keyword search (#21), profile editing (#22), follower lists (#23), password change (#24), tests on pull requests (#25), final report (#27).

## 9. Reflection

Part of the Milestone Review, which is submitted after the presentation (05.12.2026).

## 10. AI usage summary

Most of the implementation was done by AI (Claude Code). I chose the general architecture and the tech stack, read the code and tried the site myself. The larger tasks are listed in [AI_USAGE.md](https://github.com/sarpacar197/swe573-project/blob/main/AI_USAGE.md).

## 11. Individual contributions

**Member:** Sarp Acar

**Responsibilities:** individual project.

**Main contributions:** I chose the general architecture and the tech stack and read the code. I set up the Render and Cloudinary accounts and the deployment, loaded the demo data, merged the pull requests and recorded the demo video. Most of the implementation was done by AI, see section 10.

**API contribution:** `POST /api/crafts/{id}/stories/`, example in section 5. It adds a making story to a craft. The author is the owner of the token and the craft comes from the address.

**Code-related issues:** #4 to #17, see the table.

**Non-code issues:** [#3](https://github.com/sarpacar197/swe573-project/issues/3) requirements and design, [#18](https://github.com/sarpacar197/swe573-project/issues/18) this report.

**Pull requests:** pull requests #28 to #43 were merged without a review on GitHub. There were no merge conflicts.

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

**Additional information:** the commits for this milestone are from 27 to 30 November.

## 12. References

Photos in the demo data, from Wikimedia Commons:
- [Wool Carpet (Medallion Kind)](https://commons.wikimedia.org/wiki/File:Wool_Carpet_(Medallion_Kind).jpg), public domain
- [Eastern Anatolian kilim, Yaşar Museum](https://commons.wikimedia.org/wiki/File:Eastern_Anatolian_kilim,_20th_century,_Ya%C5%9Far_Museum.jpg), Koray, CC BY-SA 4.0
- [Kütahya City Museum 9118](https://commons.wikimedia.org/wiki/File:K%C3%BCtahya_City_Museum_9118.jpg), Dosseman, CC BY-SA 4.0
- [Iznik Tile, 1560](https://commons.wikimedia.org/wiki/File:Unknown,_Turkey,_1560_-_Iznik_Tile_-_Google_Art_Project.jpg), public domain
- [Pottery workshop in Avanos](https://commons.wikimedia.org/wiki/File:In_a_pottery_workshop_in_Avanos,_Cappadocia,_Turkey,_May,_2015-1.jpg), Alexey Komarov, CC BY-SA 4.0

Libraries: see [requirements.txt](https://github.com/sarpacar197/swe573-project/blob/main/requirements.txt).

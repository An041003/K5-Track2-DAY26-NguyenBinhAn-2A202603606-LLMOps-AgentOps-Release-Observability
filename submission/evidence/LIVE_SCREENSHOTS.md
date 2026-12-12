# Actual UI screenshot index

Screenshots are native browser captures of real Langfuse/GitHub pages. No generated UI, DOM fabrication or status changes. Table metadata column was hidden through the normal Langfuse Columns menu to avoid exposing keys. Raw API exports and browser authentication remain private and are not part of this public package.

Latest UTF-8 stable has local registry version4; latest hotfix has version5. PR2 red screenshot is the earlier immutable hotfix version3; the current UTF-8 hotfix version5 has its own actual red check in PR4, local CI FAIL log and traced release evidence. PR3 has been merged; PR2 and PR4 remain unmerged. GitHub events shown are workflow_dispatch, not an automatically observed pull_request trigger.

| Purpose | Image | Real trace/check reference | Pixels | SHA256 |
|---|---|---|---|---|
| CP1 Example 1 / tool | [langfuse-cp1-example1.png](langfuse-cp1-example1.png) | `a044f973647a36aa63d4263ca959b477` | 1600x1100 | `ae329912ad2bdb5dbfdbe4c61552127bc3f02f3b8deee282534829b00b92692d` |
| CP1 Example 2 / tags + metadata | [langfuse-cp1-example2-metadata.png](langfuse-cp1-example2-metadata.png) | `ab0790350d77bbd2258667db725e799e` | 1600x1100 | `2de5918a284273b7f49a705ba298d3491e779df03ca622ca4c5570ae3cfae961` |
| CP1 Example 2 / trace attributes | [langfuse-cp1-example2-trace-attributes.png](langfuse-cp1-example2-trace-attributes.png) | `ab0790350d77bbd2258667db725e799e` | 1600x1100 | `81884641b60f67fad749700d9858ba54c3c21b404aeb6c83107bbf557926723c` |
| CP1 Example 3 / agent tree | [langfuse-cp1-example3-pipeline.png](langfuse-cp1-example3-pipeline.png) | `9c417cd45546aa3c59dcfabb848ea1de` | 1600x1100 | `e772ede6f9590295eab6856d954073bcb0c603e02825859d73d3b9d109031504` |
| CP1 Example 3 / writer input + tokens | [langfuse-cp1-example3-writer-tokens.png](langfuse-cp1-example3-writer-tokens.png) | `9c417cd45546aa3c59dcfabb848ea1de` | 1600x1100 | `93d06dbb6522b1c414e87dfda12122ce04f7b912288d1b6d473e8340ddaab48a` |
| CP1 Example 4 / feedback score | [langfuse-cp1-example4-score.png](langfuse-cp1-example4-score.png) | `fb2095aa316dbdfa90a13c35232c6034` | 1600x1100 | `e0aad91f442f7ff152895a01bdc2f15d91a6ef84fde403c77ccf9a656dfe73ca` |
| CP2 / filter v1 (30 roots: baseline20 + limit10) | [langfuse-cp2-v1-version-filter.png](langfuse-cp2-v1-version-filter.png) | `v1-417e8368` | 1600x1100 | `b640a309b6a031ec0ae244c85976d6b0005ac3907ea31ed4a4d31ac1d26a150d` |
| CP2 / T003 baseline error | [langfuse-cp2-v1-T003.png](langfuse-cp2-v1-T003.png) | `25ca5e5eb2606cd5cafe3dc2660a49f6` | 1600x1100 | `8b4a7ad6e0ee1ca4bbac8417871fbd0ac0a2787c81456db1d0271175aa729b15` |
| CP2 / T007 baseline error | [langfuse-cp2-v1-T007.png](langfuse-cp2-v1-T007.png) | `3bdf2b51ffb350a7a07c68ef51ab8700` | 1600x1100 | `ff78b74fd873b3a2f18e5a7c5d870ec8cebc416c4bc3f7e8ea2eb77ed42179df` |
| CP4 / T003 UTF-8 stable | [langfuse-cp4-utf8-T003.png](langfuse-cp4-utf8-T003.png) | `f6d22d4658762f623b4d14288b4a0b6c` | 1600x1100 | `cf2e247f1f8faf4e2d2bdb0777cd922e8eebf7eaa70368e53b78f77ff31605d4` |
| CP4 / T007 UTF-8 stable | [langfuse-cp4-utf8-T007.png](langfuse-cp4-utf8-T007.png) | `519540c112670b9636bdfd4b58a9433a` | 1600x1100 | `2d970a5e21354315b0357357f030e60f8bf1cc22f4e1fb2f08b4345e776c118f` |
| CP5 / T001 truncated hotfix | [langfuse-cp5-hotfix-utf8-T001.png](langfuse-cp5-hotfix-utf8-T001.png) | `2c693e62f5c7f17ca33f8ec325f4077a` | 1600x1100 | `f34e4b96825a6e3433298de899a12671348b04562a59f10d07085b5120400cb6` |
| CP5 / T002 truncated hotfix | [langfuse-cp5-hotfix-utf8-T002.png](langfuse-cp5-hotfix-utf8-T002.png) | `75b43aba41a0a8f1866ff94f5c41c9a1` | 1600x1100 | `0fa20337e198f27c4e7c625c278e44dab86bb41d8213f143e6c3ff21b125f90b` |
| CP5 / final production label after rollback | [langfuse-cp5-rollback-production-label.png](langfuse-cp5-rollback-production-label.png) | `Local registry v4 maps to Langfuse Prompt version1` | 1600x1100 | `cf4636ddaa6d9da1be96bcc3eaca1bcb34f9b31d7a9785f02343d33bcc7ed9a7` |
| CP5 / final stable config, max_tokens256 | [langfuse-cp5-rollback-stable-config.png](langfuse-cp5-rollback-stable-config.png) | `sha256:8e381a270299917b` | 1600x1100 | `8f4081fe4bf79873ee5df861ff6b2eb248112126e8d06772094c96fb89a4037f` |
| GitHub PR3 actual successful check / dispatch | [pr3-actual-check-green.png](pr3-actual-check-green.png) | `check_run_id=150577636035` | 1600x1441 | `8c557c3943f8f9311d83d2c59d20d012b6ae363afa86ac521b6fd23445a4b3b7` |
| GitHub PR2 actual failed check / original hotfix / dispatch | [pr2-actual-check-red.png](pr2-actual-check-red.png) | `check_run_id=150574064769` | 1600x1441 | `a961792d21bf9ef10f8b38c053276d03eff6bb4d5d22845f71953ca267b96c19` |
| GitHub PR4 actual failed check / UTF-8 hotfix / dispatch | [pr4-actual-check-red.png](pr4-actual-check-red.png) | `check_run_id=150622673377; head6253beb` | 1600x1441 | `0862329f7e21677ff0497e5387c02b13fd193f482f1560be589bd63d1f94fab3` |
| GitHub PR3 merged stable candidate | [pr3-merged-publication.png](pr3-merged-publication.png) | `merge e815f9ed421bfb5d6d6d5b9233c210a413f6ec19` | 1600x1441 | `d6638cc7458b4150a649b9d1aca2f397bc3c7c82f332aa2010956b8383d01f1f` |

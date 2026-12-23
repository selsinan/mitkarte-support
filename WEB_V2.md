# MitKarte web preview

Run `python3 build.py` to refresh the three homepages. Serve locally with `python3 -m http.server 8836 --bind 127.0.0.1`. Switch languages at the top. Test the bakery dialogue, flip all three cards, try both quiz outcomes at #lumi, scan the sample note, and play each practice clip. The sample uses preset text and no camera.

The bakery, rainy scene and word illustrations come from MitKarte. Six German recordings reuse the existing app library. The five silent clips and matching stills come from the Kartigel practice animations. Nunito and Caveat are bundled with OFL notices in media/type.

The shared measurement script checks the exact production origin, allowed homepage paths, query and fragment, and positive consent. No external measurement on local previews. Test with `node check-consent.cjs` using stubbed calls.

Keep the production Pages source in place until the domain move has been approved. Check private Pages availability, domain verification, DNS, HTTPS, CNAME, .nojekyll, association file and both invitation schemes before switching. Keep the prior Pages source available for rollback.

# SOGIS Java Platform

Use `implementation platform('ch.so.agi:java-platform:4.2.1-1')` with Gradle
or import the POM in Maven dependencyManagement. This imports only Spring
Boot 4.2.1. Pin the Boot plugin separately. The revision starts at 1 per
Boot version. Update consumer expectations separately. Remove temporary
constraints once Boot covers the fix and both graphs agree again.

## Verify

Use Docker (linux/amd64), Bash, Python 3, Maven 3.9 with a supported JDK.
Export SOGEO_MAVEN_MIRROR_USERNAME and SOGEO_MAVEN_MIRROR_PASSWORD for
read access to https://jars.sogeo.services/maven-all. Run from checkout root.

    export BUILDER=$(cat builder.txt)
    tests/verify
    tests/negative
    tests/verify snapshot

For the offline HTTP credential test point GRADLE_DIST at the extracted
Gradle 9.9.4 distribution, then run tests/mock. Only dummy accounts are used.
The three consumers use empty caches. See results/ for resolved versions.
For post-publication checks use tests/verify snapshot remote or
tests/verify release remote. The public platform is read from the matching
https://jars.sogeo.services/releases or /snapshots repository.

## Initial publication

Only the reviewed main revision may run publish.yml manually.
First choose snapshot, inspect the timestamped POM and module, checksums
and consumer reports. After independent approval choose release on the same
commit. SOGEO_MAVEN_USERNAME and SOGEO_MAVEN_PASSWORD are deployment-only
Actions secrets. No retries after ambiguous uploads. Check the directory
and metadata first. Never replace a release. Roll back consumers to their
previous verified coordinate or defer adoption for the first release.

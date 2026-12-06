# Release checklist

- [ ] Complete source tree, tests, packaging scripts and documentation present
- [ ] Review staged changes and scan working tree plus history for credentials
- [ ] Rotate any previously exposed keys; never commit replacement keys
- [ ] Pin CI actions to verified commit SHAs and lock build dependencies
- [ ] Run CI on native targets; investigate all failures
- [ ] Enable private vulnerability reporting, dependency alerts, secret scanning/push protection and branch rules where available
- [ ] Verify direct/transitive licenses, bundle required notices and generate SBOM
- [ ] Confirm product version and edition from source
- [ ] Build native release artifacts; inspect actual contents
- [ ] Validate install, launch, core functionality, upgrade and uninstall on each claimed platform
- [ ] Generate SHA-256 for actual assets and verify against downloads
- [ ] Document unsupported features and platforms
- [ ] Owner approves distribution terms and release
- [ ] Create a draft GitHub prerelease, attach only validated assets and checksums, then publish after review

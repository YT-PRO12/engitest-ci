## Change summary
<!-- Describe the engineering calculation, package, or CI behavior changed. -->

## Numerical contract
- [ ] Units and assumptions are documented.
- [ ] Physical/domain validation rejects invalid values deliberately.
- [ ] Boundary, zero, overflow, NaN, and infinity cases are considered.
- [ ] No formula is presented as a validated equipment design guarantee.

## Verification
Commands actually run:
```text
<!-- List exact pytest, coverage, build, wheel smoke, and Jenkins checks. -->
```
- [ ] Assertion-based tests cover the changed numerical contract.
- [ ] Built wheel installs and imports from an isolated environment when packaging changes.
- [ ] CI evidence is distinguished from locally executed checks.

## Reviewer notes
<!-- Include compatibility, packaging, and pipeline implications. -->
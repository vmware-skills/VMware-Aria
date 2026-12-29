# Fleet LCM component reads (unreleased candidate)

Use `list_fleet_lcm_components` and `get_fleet_lcm_component` for management-component inventory. They query the separate Fleet service, while existing Fleet certificates/domains and monitoring tools keep using Operations suite-api.

Configure an explicit alias in `~/.vmware-aria/config.yaml`:

```yaml
fleet_targets:
  fleet-lab:
    host: fleet.example.com
    operations_host: ops.example.com
    username: service-account
    port: 443
    operations_port: 443
    verify_ssl: true
    operations_verify_ssl: true
    auth_source: LOCAL
    environment: lab
```

Aliases must differ from `targets` aliases. Store the password using the existing `.env` convention `VMWARE_ARIA_FLEET_LAB_PASSWORD`; optional `VMWARE_ARIA_FLEET_LAB_USERNAME` overrides the username. Credentials resolve together on every call. The endpoint/environment configuration is a process snapshot shared by transport and role resolution: restart the CLI/server after editing Fleet targets. Use an account scoped to the required platform reads; the minimum component-read privilege/role is still unverified.

The configured Operations endpoint acquires an OpsToken, exchanges it with `serviceKeys=["fleet-lcm"]`, then the configured Fleet endpoint receives only the resulting JWT Bearer header. No endpoint from returned service metadata is followed. Redirects are refused, TLS verification defaults on, credentials/tokens stay out of results and public errors, and authentication/permission errors stop without replay or fallback. Each call exchanges a fresh JWT; JWT lifetime is unspecified. OpsToken release is attempted during cleanup. Policy/environment/role checks and audit use the explicit Fleet alias on MCP and CLI.

```bash
vmware-aria fleet-lcm list-components --target fleet-lab --limit 50 --offset 0
vmware-aria fleet-lcm get-component COMPONENT_UUID --target fleet-lab
```

Lists expose the family items/total/next_offset envelope and fetch at most two native pages for one requested slice (limit1..100). Native requests use one-based pageNumber, pageSize100 and includeAllComponents=true. Missing/partial/inconsistent metadata, changing totals and duplicate selected identities fail with coverage unknown. Continue next_offset to traverse the inventory; live pages have no snapshot guarantee. Results contain an explicit reported-version source; installed patch/BOM, mitigation, host live-patch eligibility and Back-in-Time need separate evidence. Certificate/configuration payloads are omitted.

## Fixed contract and remaining verification

Source [official9.1.2.0 tag](https://github.com/vmware/vcf-api-specs/tree/9.1.2.0), commit c96bf07e3c239216a70739bec2e32ff086d3a622: Operations declares9.1.2.0; Fleet declares9.1.0.0. The implemented path is GET `/fleet-lcm/v1/components` and UUID detail. [KB463081](https://knowledge.broadcom.com/external/article/463081/failed-to-deploy-log-management-due-to-c.html) gives the VCF9.1 OpsToken exchange example. The floating Basic/Bearer declaration and KB462376 VSP-token/pageNumber0 example remain distinct from the fixed bearer/one-based contract. No Basic/VSP fallback is implemented. Plan/release security=[] versus401 remains outside this candidate.

Offline checks cover exact origins/headers, token omission, 401/403 and redirects without replay, invalid ids, paging boundaries/incompleteness and shared role/environment snapshot. No9.1.2 remote validation has run. This authentication change awaits independent review and remote confirmation before merge.

Remote acceptance: record exact Operations/Fleet builds and account role; use the approved configuration to list a multi-page inventory and read an exact component UUID; compare ids/counts/versions with the source and test page boundaries/empty collection. Verify a role lacking component read is refused, tokens never appear in response/stderr/audit, TLS and issuer errors stop, and JWT expiry behavior is recorded. Preserve failures/unknowns separately. Supply configuration and credentials through the approved host, not PR comments.

Component identities use the UUID value when checking detail responses and duplicate rows; original vendor spelling remains in output. Malformed UUID fields and repeated UUID values (including different letter case) leave coverage unknown.

CLI Policy denial is reported as a friendly error with exit1 and one denied audit row; the connection body is not entered.

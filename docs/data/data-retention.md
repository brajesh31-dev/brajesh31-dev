# Data retention and public history

## 1. Storage boundaries

The repository stores curated records, public observations, normalized JSON, generated graphics and website fallback data in Git. An updated file does not erase earlier commits, forks, clones, caches or published release archives. The project cannot guarantee deletion of previously public material.

## 2. Source cache and fallback

The source observation contract records attempt and success timestamps and status separately. Retaining a last successful observation after failure preserves continuity; it must not be relabeled as fresh. A cached value is not a new measurement. The project universe and coding records use their own cache/status contracts. Do not define a universal retention period where no code or policy establishes one.

## 3. Browser storage

The Arcade session records and Publication Library reading list are named session storage keys. The privacy page can inspect their presence and remove the selected keys after confirmation. It does not erase external provider records, browser logs or unrelated storage. The Contact form prepares text locally; optional status refresh is not persisted. Browser session restoration may affect local retention.

## 4. Exclusion and incident handling

Do not publish private repository identifiers, raw private editor activity, credentials, confidential logs or unnecessary personal information. Review artifacts before any release. If a credential is accidentally committed, revoke or rotate it at the issuer immediately and follow the security policy. Merely removing the latest file is insufficient.

## 5. Maintenance review

Record what is retained, the source, purpose, public scope, relevant timestamps and deletion limitations before adding a new dataset. Correct inaccuracies through the canonical producer. Do not destructively rewrite history without authorization and a specific incident plan.

See [privacy](../../PRIVACY.md), [storage architecture](../database.md), [security](../../SECURITY.md) and [data provenance](data-provenance.md).

# System Design

## Matching weights

| Component | Weight |
|---|---:|
| Category | 20% |
| Brand | 15% |
| Model | 15% |
| Color | 10% |
| Location | 15% |
| Date proximity | 10% |
| Description/features | 10% |
| Image hook | 5% |

The implementation uses deterministic string similarity for the current baseline. The `image_score` field is reserved for an OpenCV/CLIP extension without changing the data contract.

## Lifecycle

`PENDING → APPROVED → POSSIBLE MATCH → CLAIM REQUESTED → RETURNED`

Alternative terminal states are `REJECTED`, `CANCELLED`, and `EXPIRED`.

## Architecture

Browser / Mobile client → Django URLs and REST API → domain apps (`items`, `matching`, `claims`) → Django ORM → SQLite/PostgreSQL. Django Admin is the privileged operational interface.

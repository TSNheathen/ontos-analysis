Parent: #854
Inventory root: #794

# Inventory Order Commitment Integration

## Execution status

**PARK — do not implement or expand this scope during Inventory step 11.**

Resume with **#253 / step 34 — Order Commitment Gate + Order Acceptance Decision Bundle + Reconciliation (#329/#330/#331)** only after explicit product-owner/HITL activation and a change away from `status:park`.

## Purpose

Integrate Inventory Reservation Confirmation and Commitment Protection into the final Order Commitment flow while preserving Inventory proof identities, no-renewal semantics, safe Attempt closure and cross-owner recovery.

## Upstream Inventory contracts

- #840 `INVENTORY_RESERVATION_CONFIRMATION`
- #842 `INVENTORY_RESERVATION_RELEASE`
- #846 `INVENTORY_COMMITMENT_PROTECTION`
- #847 `INVENTORY_INDETERMINATE_RESERVATION_RECOVERY`
- #848 `INVENTORY_PRE_COMMIT_COMPENSATION`
- #850 `INVENTORY_CLOSED_ATTEMPT_AND_REPLACEMENT_LINEAGE`
- #854 `INVENTORY_RESERVATION_EVIDENCE_HANDOFF`
- ADR-0021 / ADR-0026

## Work when activated

- define exact orchestration order among Inventory, Payment, Approval, Assortment and other attempt-bound proofs;
- validate exact Inventory Confirmation/Protection in the Order Commitment Proof Set;
- preserve the pre-attempt Order Acceptance Decision Bundle boundary;
- define authoritative NOT COMMITTED + CLOSED AGAINST FUTURE COMMIT production by the commitment owner;
- define cross-owner Reconciliation for lost/indeterminate commit outcomes;
- prove that proven commit continues the same Inventory obligation identity;
- ensure Inventory Reservation Confirmation remains a Launch **no-renewal exception** even if other proof owners support renewal.

## Coding-agent directive while PARK

Do **not** implement Order Gate orchestration, cross-owner saga/workflow, Order commit timing or #329/#330/#331 behavior inside Inventory. Do not invent Inventory proof renewal to fit a generic proof-set mechanism.

## Activation

Only explicit product-owner/HITL activation of **#253 step 34 — Order Commitment Gate + Order Acceptance Decision Bundle + Reconciliation** plus removal/change of `status:park` activates this issue.

<!-- tax-907-backlink:start -->
## TAX #907 cross-link
This is a **peer owner integration** at the same #253 step 34 commitment gate, not a TAX dependency.

- TAX commitment-validity evidence: #944.
- Pricing commitment peer: #902.
- #329/#330/#331 later compose Inventory, Tax, Pricing and other independent owner proofs.

Inventory Reservation Confirmation keeps its own no-renewal semantics; TAX must define its own validity contract and must not inherit Inventory behavior.

**Execution gate:** cross-link only; `status:park` remains authoritative.
<!-- tax-907-backlink:end -->

<!-- availability-1014-backlink:start -->
## Availability #1014 cross-link

#1021 defines the Availability owner handoff to commitment consumers; #1022 defines Availability owner acceptance.

#877 remains the **Inventory Reservation Confirmation / Commitment Protection → Order Commitment** integration. Final commitment must preserve the distinction:

- Availability owner evidence answers the Current promise question;
- Inventory Reservation Confirmation / Commitment Protection answer the Attempt-bound stock guarantee question.

Positive Availability never substitutes for Inventory proof, and Inventory proof does not redefine Availability.

**Execution gate:** cross-link only. `status:park` remains authoritative until step 34 is explicitly activated and its status is changed.
<!-- availability-1014-backlink:end -->

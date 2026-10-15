Parent: #624
Umbrella: #620

# Assortment Commercial Scope Specificity

## Canonical partial order

Commercial Scope patří `Assortment Applicability Bindingu` a po shodě Catalog specificity se porovnává jako partial order:

```text
        SLE+Channel+Market+Storefront
             /                \
 SLE+Channel+Market     SLE+Channel+Storefront
             \                /
                 SLE+Channel
```

Combined Market+Storefront scope outrankuje oba single-dimension scopes. Market-only a Storefront-only jsou **incomparable**.

## Market versus Storefront

Neexistuje universal business precedence `Market > Storefront` ani `Storefront > Market`.

Pokud při stejném Catalog ranku matchuje Market-only a Storefront-only candidate:

- ani jeden commercial scope druhý neporáží;
- subject specificity se nepoužije k rozbití této incomparability;
- same-effect maximal candidates mohou podporovat stejný outcome;
- opposing effects znamenají `Assortment Configuration Conflict` → `INDETERMINATE`.

Explicitní Binding s combined Market+Storefront scope je konkrétnější než oba a může nejednoznačnost vyřešit.

## Effect neutrality

Specificity není „DENY je přísnější“. Effect sám priority nevytváří.

## Absence semantics

Absence Marketu nebo Storefrontu na validním Bindingu znamená deklarovaný broader scope. Missing mandatory SLE/Channel je invalid configuration. Scope se nikdy nedopočítává z hostname, locale, account type nebo technického pořadí.

## Acceptance

Commercial Scope je partial order, ne lineární žebříček; Market-only a Storefront-only jsou incomparable; combined scope outrankuje oba; higher-axis incomparability se lower-axis specificity nerozbíjí; effect prioritu nevytváří.
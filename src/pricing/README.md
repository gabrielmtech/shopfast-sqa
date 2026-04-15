# ShopFast - Mini SQAP (Software Quality Assurance Plan)

## Política de Quality Gate (IEEE 730 - Enforcement)

### Regra 1 — Validação Transacional Obrigatória (Fail Fast)
Nenhuma aplicação de cupom pode ser executada sem validação explícita de saldo disponível no meio de pagamento.

**Enforcement Automatizado:**
- Pipeline CI/CD bloqueia merge se:
  - Testes falharem
  - Cobertura < 90% no domínio de pricing/pagamento

---

### Regra 2 — Isolamento de Domínio Crítico (Clean Architecture)
Regras críticas (cupom, pagamento, frete) não podem depender de UI ou API externa.

**Enforcement Automatizado:**
- Lint arquitetural bloqueia imports externos na camada de domínio
- Build falha automaticamente em caso de violação

---

## Sumário Executivo — Gestão de Risco (Matriz PxI)

| Fator          | Avaliação |
|----------------|----------|
| Probabilidade  | Alta     |
| Impacto        | Crítico  |
| Classificação  | Risco Extremo (5x5) |

**Descrição do Incidente:**
A falha ocorreu pela ausência de validação transacional entre aplicação de cupom e confirmação de pagamento, permitindo estados inconsistentes e despacho de produtos sem compensação financeira.

**Mitigação via SQA:**
A implementação de Quality Gates automatizados elimina decisões baseadas na interface e força validação no domínio. Isso reduz o Change Failure Rate (DORA) ao impedir deploy de código inconsistente e garante integridade transacional por design.

---

## Snippet — Regra de Negócio (Python / Clean Code)

```python
def calculate_final_price(original_price, coupon, payment):
    validate_payment(payment, original_price)

    if is_black_friday_coupon(coupon):
        return apply_discount(original_price, 50)

    return original_price


def validate_payment(payment, amount):
    if payment["balance"] < amount:
        raise ValueError("Pagamento recusado: saldo insuficiente")


def is_black_friday_coupon(coupon):
    return coupon is not None and coupon.get("code") == "BLACK50"


def apply_discount(price, percentage):
    return price * (1 - percentage / 100)

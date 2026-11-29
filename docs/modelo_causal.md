# Modelo causal

Resumo do modelo causal central (§3).

## Arquitetura
\(E_t \to X_t \to R_t \to M_t \to A_t \to E_{t+1}\) (ambiente → sensores → rede regulatória → metabolismo → ação → ambiente).

## Estado bioenergético
\(B_t = w_1[ATP/ADP] + w_2[NADH/NAD^+] + w_3\Delta p - w_4 ROS - w_5 D\), normalizado \(B_t\in[0,1]\).
Regimes: \(B_t>0.7\) abundante; \(0.4<B_t\le0.7\) intermediário; \(0.2<B_t\le0.4\) estresse; \(B_t\le0.2\) crítico.

## Rede regulatória adaptativa
\(\tau_g \dot g_{ij} = g_{ij}[\Delta x_{ij}^2 - c_{ij}(B_t) - k g_{ij}^{\gamma-1}]\), com \(c_{ij}(B_t)=c_{0,ij}+\alpha(1-B_t)\).

## Fenótipo
\(\text{fenótipo}=f(G,E,B,H,\xi)\).

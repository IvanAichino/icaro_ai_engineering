content='Claro. Pensá el **JWT** como una **pulsera de acceso a un evento**: si alguien la copia, puede entrar como si fuera vos hasta que caduque. Por eso las buenas prácticas apuntan a **reducir el valor de esa copia** y **limitar cuánto dura útil**.\n\n## Mejores prácticas para manejo de JWT\n\n### 1) Usá JWT solo cuando tenga sentido\nJWT sirve bien para:\n- autenticación stateless\n- APIs\n- servicios distribuidos\n\nNo es ideal para:\n- sesiones muy simples donde una cookie de servidor alcanza\n- datos sensibles dentro del token\n\n**Analogía:** no uses una llave maestra para abrir una puerta si una llave normal alcanza.\n\n---\n\n### 2) Mantené el JWT corto de vida\nUsá `exp` con expiración breve:\n- access token: 5–15 min, típicamente\n- refresh token: más largo, pero con más controles\n\n**Por qué:** si se roba, el atacante lo puede usar solo poco tiempo.\n\n---\n\n### 3) Separá access token y refresh token\n- **Access token**: corto, para llamar APIs\n- **Refresh token**: para pedir uno nuevo, con controles más estrictos\n\n**Analogía:** el access token es una “entrada del día”; el refresh token es la “credencial para pedir una nueva entrada”.\n\n---\n\n### 4) Firmá los JWT correctamente\nUsá algoritmos fuertes:\n- recomendado: **RS256 / ES256**\n- evitá confiar ciegamente en algoritmos elegidos por el cliente\n- no aceptes `alg: none`\n\n**Buenas prácticas:**\n- validá siempre la firma\n- fijá el algoritmo esperado en el backend\n- rotá claves periódicamente\n\n**Analogía:** no aceptes un sello “dibujado a mano”; verificá que venga con el sello oficial.\n\n---\n\n### 5) Validá claims importantes\nNo alcanza con que el token esté firmado. También validá:\n- `iss` (issuer)\n- `aud` (audience)\n- `exp` (expiración)\n- `nbf` (not before)\n- `iat` si aplica\n- `sub` si representa al usuario\n\n**Analogía:** no basta con que el carnet sea auténtico; también tiene que decir que sirve para este lugar, hoy, y para esta persona.\n\n---\n\n### 6) No metas datos sensibles dentro del JWT\nAunque esté firmado, **no está cifrado** por defecto.  \nCualquiera que lo vea puede leer su contenido.\n\nEvitar incluir:\n- contraseñas\n- tokens de terceros\n- datos personales sensibles\n- secretos internos\n\n**Analogía:** es como mandar una carta en sobre transparente con sello oficial.\n\n---\n\n### 7) Guardalo de forma segura en el cliente\nDepende del tipo de app:\n\n#### En navegador\n- preferible: **cookies `HttpOnly`, `Secure`, `SameSite`**\n- evitá guardar access tokens en `localStorage` si podés\n\n**Por qué:** `localStorage` es más expuesto a robo por XSS.\n\n#### En apps móviles\n- usar almacenamiento seguro del sistema\n- no en texto plano\n\n**Analogía:** guardá la llave en una caja fuerte, no debajo del felpudo.\n\n---\n\n### 8) Protegé contra XSS y CSRF\nSi usás cookies:\n- `HttpOnly` para que JS no lea el token\n- `Secure` para HTTPS\n- `SameSite` según tu flujo\n\nSi usás tokens en headers:\n- reforzá defensa contra **XSS**\n\n**Importante:** cada modelo tiene riesgos distintos.\n\n---\n\n### 9) Implementá revocación o invalidación\nJWT es stateless, pero en la práctica necesitás poder invalidar:\n- logout\n- usuario comprometido\n- cambio de contraseña\n- revocación de refresh token\n\nOpciones:\n- blacklist de tokens/jti\n- whitelist de refresh tokens\n- rotación con detección de reutilización\n\n**Analogía:** si te roban una pulsera, querés poder anularla en la entrada.\n\n---\n\n### 10) Usá `jti` para identificar tokens\nEl claim `jti` ayuda a:\n- rastrear tokens\n- revocarlos\n- detectar reutilización\n\nMuy útil con refresh tokens.\n\n---\n\n### 11) Rotá claves de firma\nTener un plan de rotación:\n- publicar varias claves válidas con `kid`\n- permitir transición\n- retirar claves viejas gradualmente\n\n**Analogía:** cambiás cerraduras sin dejar la casa abierta durante el recambio.\n\n---\n\n### 12) Controlá tamaño y duración\nJWT grandes:\n- aumentan latencia\n- complican logs/headers\n- pueden saturar sistemas\n\nMeté solo lo necesario: identidad, roles mínimos, datos básicos.\n\n---\n\n### 13) No uses JWT como fuente de verdad absoluta\nEl token puede decir “rol admin”, pero si cambió el rol hace 1 minuto, el token viejo puede seguir diciendo otra cosa hasta expirar.\n\nSi la autorización es crítica:\n- consultá backend\n- usá expiraciones cortas\n- invalidación\n- versionado de permisos\n\n---\n\n### 14) Siempre HTTPS\nSin HTTPS, el token viaja como una credencial visible en la ruta.\n\n**Regla de oro:** JWT sin TLS es como mandar una llave por correo abierto.\n\n---\n\n### 15) Logging seguro\nNunca registres:\n- JWT completos\n- refresh tokens\n- headers de autorización\n\nSi necesitás trazabilidad:\n- logueá `jti`, `sub`, timestamps\n- redactá secretos\n\n---\n\n## Recomendación práctica rápida\nUna configuración razonable sería:\n- access token JWT de vida corta\n- refresh token rotado y almacenado seguro\n- firma con RS256/ES256\n- validación de `iss`, `aud`, `exp`\n- `HttpOnly + Secure + SameSite` si estás en navegador\n- no guardar secretos ni PII sensible dentro del token\n\n## Errores comunes\n- usar `localStorage` sin evaluar XSS\n- no validar `aud`/`iss`\n- access tokens demasiado largos\n- no tener revocación\n- confiar en claims sin verificar\n- meter demasiada información dentro del token\n\nSi querés, te puedo dar:\n1. **una checklist de implementación segura**, o  \n2. **un ejemplo de JWT seguro en Node.js / Java / Python**.' 
additional_kwargs={
    'refusal': None
} 
response_metadata={
    'token_usage': 
                   {
                       'completion_tokens': 1348, 
                       'prompt_tokens': 34, 
                       'total_tokens': 1382, 
                       'completion_tokens_details': {
                           'accepted_prediction_tokens': 0, 
                           'audio_tokens': 0, 
                           'reasoning_tokens': 0, 
                           'rejected_prediction_tokens': 0, 
                           'text_tokens': None
                        }, 
                        'prompt_tokens_details': {
                            'audio_tokens': 0, 
                            'cache_write_tokens': None, 
                            'cached_tokens': 0, 
                            'image_tokens': None, 
                            'text_tokens': None
                        }
                    }, 
    'model_provider': 'openai', 
    'model_name': 'gpt-5.4-mini-2026-03-17', 
    'system_fingerprint': None, 
    'id': 'chatcmpl-EsuYcKHoWkZcxdVW2Rl0w2ITF1JKt', 
    'service_tier': 'default', 
    'finish_reason': 'stop', 
    'logprobs': None, 
    'normalized_finish_reason': 'stop'
} 
id='lc_run--01a256fd-bfd1-7224-8067-da80820732bd-0' 
tool_calls=[] 
invalid_tool_calls=[] 
usage_metadata={
    'input_tokens': 34, 
    'output_tokens': 1348, 
    'total_tokens': 1382, 
    'input_token_details': {
        'audio': 0, 
        'cache_read': 0
    }, 
    'output_token_details': {
        'audio': 0,
        'reasoning': 0
        }
}
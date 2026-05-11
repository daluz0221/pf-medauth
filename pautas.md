## Proyecto 1 — API de Autenticación con Seguridad Clínica

### Descripción
Sistema de autenticación diseñado bajo estándares de seguridad propios de entornos médicos y financieros (HIPAA-inspired): JWT con rotación de tokens, 2FA obligatorio, roles clínicos diferenciados, auditoría de accesos y bloqueo por actividad sospechosa. En HealthTech, la identidad es el primer escudo de protección de datos sensibles de pacientes.

### Lineamientos
- Registro, login, logout y recuperación de contraseña segura
- JWT con access + refresh token y blacklist al cerrar sesión
- 2FA con TOTP (Google Authenticator / Authy)
- Roles clínicos: `superadmin`, `doctor`, `nurse`, `receptionist`, `patient`, `auditor`
- Permisos granulares: un `nurse` puede ver expedientes pero no modificar diagnósticos
- Bloqueo de cuenta tras N intentos fallidos con notificación al administrador
- Log de auditoría de accesos: IP, user-agent, timestamp, rol, recurso accedido
- Política de contraseñas configurable (expiración, complejidad)

### Requisitos

#### Mínimos (funcional y presentable)
- [ ] CRUD de usuarios vía API REST con DRF
- [ ] JWT con `djangorestframework-simplejwt` + blacklist
- [ ] 2FA con `django-otp` o `pyotp`
- [ ] Roles clínicos con permisos granulares por endpoint
- [ ] Documentación con Swagger/OpenAPI (`drf-spectacular`)
- [ ] Docker + docker-compose

#### Deseables (buenas prácticas)
- [ ] Tests unitarios e integración con `pytest-django` (cobertura >80%)
- [ ] Bloqueo temporal de cuenta con Redis (conteo de intentos fallidos)
- [ ] Rate limiting con `django-ratelimit`
- [ ] Modelo `AuditLog` persistido en DB con todos los accesos a datos clínicos
- [ ] Variables de entorno con `django-environ`

#### Óptimos (producción-ready)
- [ ] CI/CD con GitHub Actions (lint + tests automáticos)
- [ ] Notificación por email ante acceso desde dispositivo nuevo (Celery)
- [ ] Exportación del log de auditoría para compliance regulatorio (CSV cifrado)
- [ ] Sección en README con consideraciones de cumplimiento HIPAA/GDPR
- [ ] Pre-commit hooks (black, flake8, isort)

### Conceptos semi-senior que demuestra
- Autenticación stateless segura con JWT y gestión de sesiones médicas
- 2FA y hardening de acceso para entornos regulados (HIPAA/GDPR)
- Roles y permisos clínicos granulares con DRF
- Auditoría de accesos a datos sensibles de pacientes
- Containerización y buenas prácticas de seguridad en salud digital

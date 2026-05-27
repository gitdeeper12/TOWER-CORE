# Security Policy for TOWER-CORE (TOWER-SAFETY-01)

## Supported Versions

| Version | Supported | Notes |
|---------|-----------|-------|
| 1.0.x | ✅ Yes | Current stable |
| < 1.0 | ❌ No | Pre-release only |

## Reporting a Vulnerability

Please report via email to: gitdeeper@gmail.com

## Security Considerations

### DFMM (Dynamic Frequency Monitoring)
- Input validation on acceleration data
- Frequency bounds checking (0.1-10 Hz)

### SJFAM (Fatigue Assessment)
- Stress range validation
- Damage accumulation bounds

### GSOAM (Stability Assessment)
- Overturning factor verification
- Gust response validation

## Responsible Disclosure

1. Reporter notifies us privately
2. We confirm and develop fix (7-14 days)
3. Fix released with patch version
4. Public disclosure after 30 days

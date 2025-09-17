# Bug: {{ title or "Bug Report" }}

## Status: OPEN

## Problem Description
Brief description of what went wrong.

## Impact
- **Severity**: [Critical|High|Medium|Low]
- **Priority**: [P0|P1|P2|P3]  
- **Users Affected**: 
- **Systems Affected**: 
{% if submodule %}
- **Submodule**: {{ submodule }}
{% endif %}

## Environment
- **OS**: 
- **Browser/Client**: 
- **Version**: 
- **Configuration**: 

## Steps to Reproduce
1. 
2. 
3. 

## Expected Behavior
What should have happened.

## Actual Behavior  
What actually happened.

## Screenshots/Logs
```
# Error logs, stack traces, screenshots, etc.
```

## Root Cause Analysis

### Investigation
- 

### Technical Analysis
- 

### Contributing Factors
- 

## Solution

### Fix Implemented
- 

### Code Changes
- Files modified: 
- Key changes: 

### Testing
- [ ] Unit tests updated
- [ ] Integration tests passed
- [ ] Manual testing completed
- [ ] Regression testing done

## Prevention

### Process Improvements
- 

### Code Improvements
- 

### Monitoring/Alerting
- 

## Related Issues
- Related bugs: 
- Dependencies: 
- Follow-up tasks: 

## Timeline
- **Reported**: {{ date }}
- **Investigated**: 
- **Fixed**: 
- **Deployed**: 
- **Verified**: 

## Rollback Plan
- 

---
*Created with vdev on {{ date }} at {{ time }}*
{% if submodule %}*Affected submodule: {{ submodule }}*{% endif %}

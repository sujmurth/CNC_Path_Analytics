# Path Analytics gRPC Subscription Tool

This repository contains tools for subscribing to Cisco Crosswork Path Analytics via  API and gRPC with variablized authentication.

## Requirements

- Postman Client - Run API to Register , Get Registration and Unregister Paths
- `grpcurl` - gRPC command-line tool
- `curl` - For token authentication
- `python3` - For JSON beautification (optional)

## Files
- Postman Collection - 'CW_Path_Analytics.postman_collection.json'
- `get_bearer_token.sh` - Authentication token retrieval script with environment variables
- `pa.protoset` - Protocol buffer definitions for Path Analytics gRPC service  
- `json_beautifier.py` - Python script to beautify streaming JSON output ( Optional )
- Give executable permissions to files.

## Quick Start

### 1. CNC Path Analytics API 
  a. Import Postman Collectiont to your postman client 
  b. Follow the API to Register, Get Registration List and Unregister

### 2. Set Environment Variables on Terminal ( Optional ) 
```bash
export BASE_URL='https://your-cncserver-ip:30603'
export USERNAME='your-username'  
export PASSWORD='your-password'
```

### 3. Basic Subscription (All Paths) :
```bash
grpcurl -v -protoset pa.protoset -d '{}' -insecure \
  -H "Authorization: Bearer $(./get_bearer_token.sh)" \
  your-server-ip:30603 rca.analytics.PathAnalytics/Subscribe
```
  ### Basic Subscription (All Paths) in 1 cli 
```
export BASE_URL='https://your-cncserver-ip:30603' && export USERNAME='your-username' && export PASSWORD='your-password' && grpcurl -v -protoset pa.protoset -d '{}' -insecure -H "Authorization: Bearer $(./get_bearer_token.sh)" your-cncserver-ip:30603 rca.analytics.PathAnalytics/Subscribe
```

### 4. Filtered Subscription (Specific Source/Destination)
```bash
grpcurl -v -protoset pa.protoset -d '{
  "pathKey": {
    "source": {
      "v6": "IAEAAAEJAAAAAAAAAAAAAQ=="
    },
    "destination": {
      "v6": "IAEAAAEBAAAAAAAAAAAAAQ=="
    },
    "color": 128
  }
}' -insecure \
-H "Authorization: Bearer $(./get_bearer_token.sh)" \
your-server-ip:30603 rca.analytics.PathAnalytics/Subscribe
```

### 4. With JSON Beautification ( optional)
```bash
grpcurl -v -protoset pa.protoset -d '{}' -insecure \
  -H "Authorization: Bearer $(./get_bearer_token.sh)" \
  your-server-ip:30603 rca.analytics.PathAnalytics/Subscribe | \
  python3 json_beautifier.py
```

### 5. With Timestamps ( Optional )
```bash
grpcurl -v -protoset pa.protoset -d '{}' -insecure \
  -H "Authorization: Bearer $(./get_bearer_token.sh)" \
  your-server-ip:30603 rca.analytics.PathAnalytics/Subscribe | \
  while IFS= read -r line; do echo "[$(date '+%H:%M:%S')] $line"; done
```

## Authentication Token Script

The `get_bearer_token.sh` script now uses environment variables:

- `BASE_URL` - Crosswork server URL (e.g., https://your-cncserver-ip:30603)
- `USERNAME` - Login username  
- `PASSWORD` - Login password

This allows for flexible configuration without hardcoded credentials.

## IPv6 Address Encoding

The API uses base64-encoded IPv6 addresses. To decode:

```python
import base64, socket
source_b64 = 'IAEAAAEJAAAAAAAAAAAAAQ=='
source_bytes = base64.b64decode(source_b64)
ipv6_addr = socket.inet_ntop(socket.AF_INET6, source_bytes)
print(f'IPv6: {ipv6_addr}')  # Output: 2001:0:109::1
```

To encode IPv6 for API requests:
```python
import base64, socket
ipv6_addr = '2001:0:109::1'
bytes_addr = socket.inet_pton(socket.AF_INET6, ipv6_addr)  
b64_addr = base64.b64encode(bytes_addr).decode()
print(f'Base64: {b64_addr}')
```

## Example Output

```json
{
  "pathEntries": [
    {
      "pathKey": {
        "source": { "v6": "IAEAAAEJAAAAAAAAAAAAAQ==" },
        "destination": { "v6": "IAEAAAEBAAAAAAAAAAAAAQ==" },
        "color": 128
      },
      "timestamp": "2026-03-22T13:20:07.244216933Z",
      "operation": "PATH_OPERATION_UPDATE_STABLE",
      "info": {
        "sourceName": "R9",
        "destinationName": "R1",
        "metricType": "METRIC_TYPE_DELAY",
        "metricValue": 24,
        "numPaths": 2,
        "pathLinks": [...],
        "minPathPropagationDelay": 24,
        "maxPathPropagationDelay": 24,
        "avgPathPropagationDelay": 24,
        "minPathCapacity": 1250000000,
        "estPathCapacity": 2500000000
      }
    }
  ]
}
```

**Note**: Update server IPs, credentials, and IPv6 addresses according to your environment.

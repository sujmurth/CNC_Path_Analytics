#!/usr/bin/env python3
import sys
import json
import re

def beautify_json_stream():
    """
    Reads streaming JSON from stdin and outputs beautified JSON
    """
    buffer = ""
    brace_count = 0
    in_json = False
    
    try:
        for line in sys.stdin:
            line = line.strip()
            
            # Skip non-JSON lines (headers, metadata, etc.)
            if not line or line.startswith('Resolved method') or line.startswith('Request metadata') or line.startswith('Response') or line.startswith('authorization:') or line.startswith('cache-control:') or line.startswith('content-') or line.startswith('date:') or line.startswith('permissions-') or line.startswith('referrer-') or line.startswith('server:') or line.startswith('strict-') or line.startswith('x-'):
                if not in_json:
                    print(line)
                continue
            
            # Detect start of JSON
            if line.startswith('{') and not in_json:
                in_json = True
                buffer = ""
                brace_count = 0
            
            if in_json:
                buffer += line
                
                # Count braces to detect complete JSON objects
                brace_count += line.count('{') - line.count('}')
                
                # When braces are balanced, we have a complete JSON object
                if brace_count == 0:
                    try:
                        # Parse and beautify the JSON
                        json_obj = json.loads(buffer)
                        pretty_json = json.dumps(json_obj, indent=2, ensure_ascii=False)
                        print("=" * 80)
                        print("📊 PATH ANALYTICS UPDATE")
                        print("=" * 80)
                        print(pretty_json)
                        print("=" * 80)
                        print()
                        sys.stdout.flush()
                    except json.JSONDecodeError:
                        # If JSON is invalid, just print the raw buffer
                        print(buffer)
                    
                    # Reset for next JSON object
                    buffer = ""
                    in_json = False
                    brace_count = 0
    
    except KeyboardInterrupt:
        print("\n🛑 Stream stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    beautify_json_stream()
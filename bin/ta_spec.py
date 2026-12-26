"""API description of this add-on, read by ta_core."""
ADDON = "TA-netbird_for_splunk"
ROOT = "ta_netbird_for_splunk"
STREAMS = {'netbird_audit': {'sourcetype': 'netbird:audit',
                   'spec': {'url': '{url}/api/events/audit',
                            'headers': {'Authorization': 'Token {api_token}'},
                            'time': 'timestamp',
                            'id': 'id'}},
 'netbird_traffic': {'sourcetype': 'netbird:traffic',
                     'spec': {'url': '{url}/api/events/network-traffic',
                              'headers': {'Authorization': 'Token {api_token}'},
                              'records': 'data',
                              'time': 'window_start',
                              'start': ('start_date', 'iso'),
                              'end': ('end_date', 'iso'),
                              'overlap': 600,
                              'page': {'type': 'page',
                                       'param': 'page',
                                       'size_param': 'page_size',
                                       'size': 1000}}}}

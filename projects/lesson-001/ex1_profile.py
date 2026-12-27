source_name = 'Invoices'
document_processed = 50
avf_latency_ms = 1.5658
is_healthy = True
last_error = None

print(f"Processing {source_name} with {document_processed} till now with ${avf_latency_ms:.2f} ms Latency")

print(type(source_name))
print(type(document_processed))
print(type(avf_latency_ms))
print(type(is_healthy))
print(type(last_error))
#
# This is a placeholder file for demonstration purposes.
# In a real-world scenario, this file would contain your application code.
# Since the original file is empty, we will create a simple script
# to demonstrate basic manual OpenTelemetry instrumentation.
#

import time

# 1. OpenTelemetry Package Imports
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)

# 2. Initialization Code
# Set up a resource to identify the service
resource = Resource(attributes={
    "service.name": "my-simple-app"
})

# Set up a trace provider
trace_provider = TracerProvider(resource=resource)

# Set up a console exporter for demonstration
console_exporter = ConsoleSpanExporter()
span_processor = SimpleSpanProcessor(console_exporter)
trace_provider.add_span_processor(span_processor)

# Set the global tracer provider
trace.set_tracer_provider(trace_provider)

# Get a tracer for the current module
tracer = trace.get_tracer(__name__)

# 3. Apply Instrumentation (Manual in this case)
def do_work():
    """A simple function to demonstrate a child span."""
    with tracer.start_as_current_span("do_work") as span:
        print("Doing some work...")
        # Simulate some work by sleeping
        time.sleep(0.5)
        span.set_attribute("work.status", "completed")
        print("Work finished.")

# Main execution block
if __name__ == "__main__":
    # Start a parent span for the main execution
    with tracer.start_as_current_span("main") as main_span:
        print("Starting the main application.")
        main_span.add_event("Starting work process")
        
        do_work()
        
        main_span.add_event("Work process finished")
        print("Main application finished.")
        # The ConsoleSpanExporter will print the spans to the console
        # when the application exits or the processor is shut down.
        # For a simple script, they will appear at the end.
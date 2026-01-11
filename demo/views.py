from django.shortcuts import render
import grpc
import greet_pb2  # Adjust if your proto-generated files have different names
import greet_pb2_grpc

def index(request):
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = greet_pb2_grpc.DemoStub(channel)
        
        # Test Greeter
        hello_response = stub.SayHello(greet_pb2.HelloRequest(name="World"))
        greeting = hello_response.message
        
        # Test Calculator
        add = stub.Add(greet_pb2.CalcRequest(num1=10, num2=5)).result
        subtract = stub.Subtract(greet_pb2.CalcRequest(num1=10, num2=5)).result
        multiply = stub.Multiply(greet_pb2.CalcRequest(num1=10, num2=5)).result
        divide = stub.Divide(greet_pb2.CalcRequest(num1=10, num2=5)).result
        
        # Test Primes (collect stream)
        primes_stream = stub.GeneratePrimes(greet_pb2.PrimesRequest(max_number=30))
        primes = ' '.join(str(response.prime) for response in primes_stream)
    
    context = {
        'greeting': greeting,
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide,
        'primes': primes,
    }
    return render(request, 'demo/index.html', context)
import grpc
import greet_pb2
import greet_pb2_grpc

def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = greet_pb2_grpc.DemoStub(channel)
        
        # Test Greeter
        hello_response = stub.SayHello(greet_pb2.HelloRequest(name="World"))
        print(f"Greeter: {hello_response.message}")
        
        # Test Calculator
        add_response = stub.Add(greet_pb2.CalcRequest(num1=10, num2=5))
        print(f"Add: {add_response.result}")
        
        subtract_response = stub.Subtract(greet_pb2.CalcRequest(num1=10, num2=5))
        print(f"Subtract: {subtract_response.result}")
        
        multiply_response = stub.Multiply(greet_pb2.CalcRequest(num1=10, num2=5))
        print(f"Multiply: {multiply_response.result}")

        # Test Streaming Primes
        print("Primes up to 30:")
        primes_stream = stub.GeneratePrimes(greet_pb2.PrimesRequest(max_number=30))
        for response in primes_stream:
            print(response.prime, end=" ")
        print()    

        print("Bidirectional Math Stream (squaring numbers):")
        
        def request_gen():
            numbers_to_send = [1.5, 2, 3.14, 4, 5]
            for num in numbers_to_send:
                print(f"Sent: {num}")
                yield greet_pb2.MathStreamRequest(number=num)
        
        try:
            responses = stub.EchoMathStream(request_gen())
            for response in responses:
                print(f"Received squared: {response.squared}")
        except grpc.RpcError as e:
            print(f"Stream error: {e.details()} (status: {e.code()})")

if __name__ == "__main__":
    run()
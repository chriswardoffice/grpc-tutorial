from concurrent import futures
import grpc
import greet_pb2
import greet_pb2_grpc

class Demo(greet_pb2_grpc.DemoServicer):
    def SayHello(self, request, context):
        return greet_pb2.HelloReply(message=f"Hello, {request.name}!")

    def Add(self, request, context):
        return greet_pb2.CalcReply(result=request.num1 + request.num2)

    def Subtract(self, request, context):
        return greet_pb2.CalcReply(result=request.num1 - request.num2)

    def Multiply(self, request, context):
        return greet_pb2.CalcReply(result=request.num1 * request.num2)

    def Divide(self, request, context):
        if request.num2 == 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("Division by zero!")
            return greet_pb2.CalcReply()
        return greet_pb2.CalcReply(result=request.num1 / request.num2)

    def GeneratePrimes(self, request, contect):
        def is_prime(n):
            if n <= 1:
                return False
            if n <= 3:
                return True
            if n % 2 == 0 or n % 3 == 0:
                return False
            i = 5
            while i * i <= n:
                if n % i == 0 or n % (i + 2) == 0:
                    return False
                i += 6
            return True

        for num in range (2, request.max_number + 1):
            if is_prime(num):
                yield greet_pb2.PrimesReply(prime=num)   

    def EchoMathStream(self, request_iterator, context):
        for request in request_iterator:
            squared = request.number ** 2
            yield greet_pb2.MathStreamReply(squared=squared)
def serve():
    port = "50051"
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    greet_pb2_grpc.add_DemoServicer_to_server(Demo(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"Server started, listening on {port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
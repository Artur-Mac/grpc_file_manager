import grpc
import os
import file_manager_pb2
import file_manager_pb2_grpc

CHUNK_SIZE = 1024 * 64

class FileManagerClient:
    def __init__(self):
        self.channel = None
        self.stub = None
        self.download_dir = None
        self.client_name = None

    def configure_client(self, client_name):
        """Configura a pasta de download baseada no nome do cliente"""
        self.client_name = client_name
        self.download_dir = f"downloads_{client_name}"
        
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)
            print(f"[CORE] Pasta criada: {self.download_dir}")

    def connect(self, host='localhost', port='50051'):
        if not self.client_name:
            raise Exception("Nome do cliente não configurado.")

        try:
            self.channel = grpc.insecure_channel(f'{host}:{port}')
            self.stub = file_manager_pb2_grpc.FileServiceStub(self.channel)
            grpc.channel_ready_future(self.channel).result(timeout=2)
            return True
        except Exception as e:
            raise e

    def list_files(self):
        if not self.stub: raise Exception("Não conectado.")
        response = self.stub.ListFiles(file_manager_pb2.EmptyRequest())
        return response.files

    def upload_file(self, filepath):
        if not self.stub: raise Exception("Não conectado.")
        
        filename = os.path.basename(filepath)
        filesize = os.path.getsize(filepath)

        def chunk_generator():
            metadata = file_manager_pb2.FileMetadata(name=filename, size=filesize)
            yield file_manager_pb2.UploadRequest(metadata=metadata)
            with open(filepath, "rb") as f:
                while True:
                    chunk = f.read(CHUNK_SIZE)
                    if not chunk: break
                    yield file_manager_pb2.UploadRequest(content=chunk)

        return self.stub.UploadFile(chunk_generator())

    def download_file(self, filename):
        if not self.stub: raise Exception("Não conectado.")
        
        save_path = os.path.join(self.download_dir, filename)
        
        response_iterator = self.stub.DownloadFile(file_manager_pb2.DownloadRequest(filename=filename))
        
        with open(save_path, "wb") as f:
            for chunk in response_iterator:
                f.write(chunk.content)
        
        return save_path
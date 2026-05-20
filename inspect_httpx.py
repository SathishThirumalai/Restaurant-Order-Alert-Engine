import httpx
import inspect
print('httpx version:', httpx.__version__)
print('httpx file:', httpx.__file__)
print('Client init signature:', inspect.signature(httpx._client.Client.__init__))

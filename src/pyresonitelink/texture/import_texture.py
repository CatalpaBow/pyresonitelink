import asyncio
from pyresonitelink import client
from pyresonitelink.data import messages, responses

async def main():
    cl: client.Client = client.Client()
    await cl.connect(51579,"localhost")
    response:responses.Response = await cl.request(
        messages.ImportTexture2DFile(filePath=r"D:\Devlop\pyresonitelink\datas\サスケェ.png")
    )
    if(
        response.success
        and isinstance(response, responses.AssetData)
        and response.assetURL
    ):
        print(f"sucsess:{response.assetURL}")
    else:
        error_msg = getattr(response, "errorInfo", None) or "Unknown error"
        print(f"Error: {error_msg}")

if __name__ == "__main__":
    asyncio.run(main())



#テクスチャをすべてインポート


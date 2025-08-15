from src.backend.code.temp import gitingest_folder


summary , tree , content=gitingest_folder(r"C:\Users\HGF1KOR\Documents\MIDAS\code\platform_repo\MiDAS-Platform\ss5-midascontextnavigator")

print(type(tree))

print(tree)

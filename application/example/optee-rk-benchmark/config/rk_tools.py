
def printToGdb(root,msg):
    root.system.workload.sendToGdb(msg)
def dump_cache(cache,root):
    tags=cache.dumpCacheTags()
    printToGdb(root,tags)
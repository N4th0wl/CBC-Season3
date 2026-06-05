# Ghidra script to decompile interesting functions
# @category: Analysis
from ghidra.app.decompiler import DecompInterface
from ghidra.util.task import ConsoleTaskMonitor

decomp = DecompInterface()
decomp.openProgram(currentProgram)

fm = currentProgram.getFunctionManager()
for func in fm.getFunctions(True):
    name = func.getName()
    addr = func.getEntryPoint()
    if func.isThunk():
        continue
    offset = addr.getOffset()
    if offset < 0x140003000:
        results = decomp.decompileFunction(func, 60, ConsoleTaskMonitor())
        if results and results.getDecompiledFunction():
            code = results.getDecompiledFunction().getC()
            print("=== FUNCTION: {} @ {} ===".format(name, addr))
            print(code)
            print("=== END FUNCTION ===")

// Ghidra script to decompile specific functions
// @category: Analysis
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.address.Address;
import ghidra.util.task.ConsoleTaskMonitor;

public class Decompile2 extends GhidraScript {
    @Override
    public void run() throws Exception {
        DecompInterface decomp = new DecompInterface();
        decomp.openProgram(currentProgram);
        
        // Target specific addresses
        long[] targets = {
            0x140001340L, // main
            0x140001260L, // fcn.140001260 - kernel launch wrapper
            0x1400018f0L, // cudaMalloc
            0x140001a30L, // cudaMemcpy
            0x1400020c0L, // cudaLaunchKernel
            0x140001670L, // another important function
            0x140001ff0L, // cudaConfigureCall
            0x140001540L, // cudaFree
        };
        
        for (long target : targets) {
            Address addr = currentProgram.getAddressFactory().getDefaultAddressSpace().getAddress(target);
            Function func = currentProgram.getFunctionManager().getFunctionAt(addr);
            if (func != null) {
                DecompileResults results = decomp.decompileFunction(func, 60, new ConsoleTaskMonitor());
                if (results != null && results.getDecompiledFunction() != null) {
                    String code = results.getDecompiledFunction().getC();
                    println("=== FUNCTION: " + func.getName() + " @ " + func.getEntryPoint() + " ===");
                    println(code);
                    println("=== END ===");
                }
            } else {
                println("No function at " + Long.toHexString(target));
            }
        }
        decomp.dispose();
    }
}

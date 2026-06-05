// Ghidra script to decompile functions
// @category: Analysis
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.util.task.ConsoleTaskMonitor;

public class Decompile extends GhidraScript {
    @Override
    public void run() throws Exception {
        DecompInterface decomp = new DecompInterface();
        decomp.openProgram(currentProgram);
        
        FunctionIterator funcs = currentProgram.getFunctionManager().getFunctions(true);
        while (funcs.hasNext()) {
            Function func = funcs.next();
            if (func.isThunk()) continue;
            long offset = func.getEntryPoint().getOffset();
            if (offset < 0x140003000L) {
                DecompileResults results = decomp.decompileFunction(func, 60, new ConsoleTaskMonitor());
                if (results != null && results.getDecompiledFunction() != null) {
                    String code = results.getDecompiledFunction().getC();
                    println("=== FUNCTION: " + func.getName() + " @ " + func.getEntryPoint() + " ===");
                    println(code);
                    println("=== END FUNCTION ===");
                }
            }
        }
        decomp.dispose();
    }
}

using Godot;

namespace Forth.Core
{
    [GlobalClass]
    public partial class Dup : Forth.BuiltInWord
    {
        public Dup(AMCForth forth, string wordset)
            : base(forth, wordset)
        {
            Name = "DUP";
            Description = "Duplicate the top entry on the stack.";
            StackEffect = "( x - x x )";
        }

        public override void Call()
        {
            Stack.Push(Stack.DataStack[Stack.DsP]);
        }
    }
}

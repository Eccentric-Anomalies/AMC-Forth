using Godot;

namespace Forth.Double
{
    [GlobalClass]
    public partial class DNegate : Forth.BuiltInWord
    {
        public DNegate(AMCForth forth, string wordset)
            : base(forth, wordset)
        {
            Name = "DNEGATE";
            Description = "Change the sign of the top stack value.";
            StackEffect = "( d - -d )";
        }

        public override void Call()
        {
            Stack.SetDint(0, -Stack.GetDint(0));
        }
    }
}

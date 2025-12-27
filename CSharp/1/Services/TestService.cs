
using System.ComponentModel.DataAnnotations;


public class TestService : ITestService
{

    public int Number { get; set; }
    public string Str { get; set; }
    public void Nothing()
    {
        Console.WriteLine("ЙоОйойойоо");
    }

}
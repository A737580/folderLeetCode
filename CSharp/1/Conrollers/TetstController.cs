using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("api/[controller]")]
public class TestController : ControllerBase
{
    public TestController()
    {

    }

    [HttpGet("ccc")]
    public IActionResult GetHello()
    {

        return Ok("Hello");
    }


}

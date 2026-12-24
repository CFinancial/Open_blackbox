// WhiteNotes 013. Lee los extractos de una carpeta y deja una fila por día hábil, también los días sin movimiento.
// La ruta, los conceptos con fecha conocida y los feriados se toman de la hoja Supuestos.
let
    Carpeta    = Excel.CurrentWorkbook(){[Name="RutaExtractos"]}[Content]{0}[Column1],
    Conocidos  = List.RemoveNulls(Excel.CurrentWorkbook(){[Name="PagosConocidos"]}[Content][Column1]),
    Feriados   = List.Transform(List.RemoveNulls(Excel.CurrentWorkbook(){[Name="Feriados"]}[Content][Column1]), Date.From),
    EsHabil    = (d as date) as logical => Date.DayOfWeek(d, Day.Monday) < 5 and not List.Contains(Feriados, d),
    Habil      = (d as date) as date => if EsHabil(d) then d else @Habil(Date.AddDays(d, 1)),
    Archivos   = Table.SelectRows(Folder.Files(Carpeta), each Text.EndsWith(Text.Lower([Name]), ".csv")),
    Leer       = (b as binary) as table =>
                    Table.PromoteHeaders(Csv.Document(b, [Delimiter=",", Encoding=65001])),
    Unidos     = Table.Combine(List.Transform(Archivos[Content], Leer)),
    Tipos      = Table.TransformColumnTypes(Unidos,
                    {{"Fecha", type date}, {"Concepto", type text}, {"Monto", type number}}, "en-US"),
    SinTraspasos = Table.SelectRows(Tipos, each [Concepto] <> "Traspaso entre cuentas"),
    Clase      = Table.AddColumn(SinTraspasos, "Tipo", each
                    if List.Contains(Conocidos, [Concepto]) then "Conocido"
                    else if [Monto] >= 0 then "Cobro" else "Pago", type text),
    // Un movimiento en fin de semana o feriado pasa al día hábil siguiente
    EnHabil    = Table.TransformColumns(Clase, {{"Fecha", Habil, type date}}),
    Suma       = (t as table, tipo as text) as number =>
                    List.Sum({0} & Table.SelectRows(t, each [Tipo] = tipo)[Monto]),
    PorDia     = Table.Group(EnHabil, {"Fecha"}, {
                    {"Cobros",          each Suma(_, "Cobro"),     type number},
                    {"PagosVariables",  each -Suma(_, "Pago"),     type number},
                    {"PagosConocidos",  each -Suma(_, "Conocido"), type number}
                 }),
    // Los días hábiles sin movimiento entran con cero, para que cada ventana tenga los días que indica Supuestos
    Calendario = List.Select(List.Dates(List.Min(PorDia[Fecha]),
                    Duration.Days(List.Max(PorDia[Fecha]) - List.Min(PorDia[Fecha])) + 1, #duration(1, 0, 0, 0)), EsHabil),
    SinMovimiento = List.Difference(Calendario, PorDia[Fecha]),
    Completo   = Table.Combine({PorDia, #table(Value.Type(PorDia), List.Transform(SinMovimiento, each {_, 0, 0, 0}))}),
    Orden      = Table.Sort(Completo, {{"Fecha", Order.Ascending}})
in
    Orden
